# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Pull strings, with their file positions, out of the supported inputs.

- T1: JSON locale files (nested keys; browser-extension messages.json reads only "message").
- Direct input: JSONL, one object per line: text, plus optional id, role, role_source, locale, facts.
- T3: string literals, template literals and JSX/HTML text in .ts .tsx .js .jsx .mjs .vue .astro
  .html. This is a lexical heuristic, not a parser: report-only (ADR 0007 point 3). Comments are
  skipped (ADR 0007 point 5); a comment may carry an ignore directive. The arguments of
  console.log/error/warn/info/debug/... calls are log messages for engineers, not UI text: their
  literals are counted (SourceScan.log_strings) and not checked.

Offsets are code points into the decoded file with any leading BOM removed (schemas-v0.md 7.1).
Nothing here imports or runs code from the scanned files.
"""

import re

from formosa_ux.engine import Unit

MAX_DEPTH = 200
JSON_WS = ' \t\n\r'
_NUMBER = re.compile(r'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')
_STR_RUN = re.compile(r'[^"\\\x00-\x1f]+')
_ESCAPES = {'"': '"', '\\': '\\', '/': '/', 'b': '\b', 'f': '\f', 'n': '\n', 'r': '\r', 't': '\t'}
# Han, CJK radicals, compatibility ideographs and the supplementary ideographic planes: a source
# literal is a T3 candidate only when it contains one of these.
CJK = re.compile('[\u2e80-\u2fdf\u3007\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff'
                 '\U00020000-\U0003ffff]')
DIRECTIVE = re.compile(r'formosa-ux-ignore-(next-line|line)\b([^\r\n]*)')
RULE_ID = re.compile(r'FUX-[A-Z]{2,8}-[0-9]{3}')
ROLE = re.compile(r'[a-z][a-z0-9_]{0,31}\Z')
LOCALE = re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,34}\Z')
FACT = re.compile(r'[a-z][a-z0-9_]{0,63}\Z')
ROLE_SOURCES = ('declared', 'framework', 'key', 'heuristic')


class InputError(Exception):
    def __init__(self, offset, message):
        super().__init__(message)
        self.offset = offset
        self.message = message


class JStr(str):
    """A decoded JSON string that remembers where each code point is stored."""


# ----------------------------------------------------------------------------- JSON

class _JsonParser:
    def __init__(self, text, base=0):
        self.text, self.pos, self.base = text, 0, base

    def fail(self, message):
        raise InputError(self.base + self.pos, message)

    def ws(self):
        t, n = self.text, len(self.text)
        while self.pos < n and t[self.pos] in JSON_WS:
            self.pos += 1

    def parse(self):
        self.ws()
        value = self.value(0)
        self.ws()
        if self.pos != len(self.text):
            self.fail('JSON 值之後還有多餘的內容')
        return value

    def value(self, depth):
        if depth > MAX_DEPTH:
            self.fail('巢狀超過 %d 層' % MAX_DEPTH)
        if self.pos >= len(self.text):
            self.fail('JSON 提早結束')
        ch = self.text[self.pos]
        if ch == '{':
            return self.obj(depth)
        if ch == '[':
            return self.arr(depth)
        if ch == '"':
            return self.string()
        for word, val in (('true', True), ('false', False), ('null', None)):
            if self.text.startswith(word, self.pos):
                self.pos += len(word)
                return val
        m = _NUMBER.match(self.text, self.pos)
        if m and m.end() > self.pos:
            self.pos = m.end()
            return float(m.group()) if any(c in m.group() for c in '.eE') else int(m.group())
        self.fail('不是 JSON 值')

    def obj(self, depth):
        self.pos += 1
        out = {}
        self.ws()
        if self.text.startswith('}', self.pos):
            self.pos += 1
            return out
        while True:
            self.ws()
            if not self.text.startswith('"', self.pos):
                self.fail('物件的 key 要是字串')
            key = str(self.string())
            if key in out:
                self.fail('重複的 key')
            self.ws()
            if not self.text.startswith(':', self.pos):
                self.fail('key 後面要有冒號')
            self.pos += 1
            self.ws()
            out[key] = self.value(depth + 1)
            self.ws()
            if self.text.startswith(',', self.pos):
                self.pos += 1
                continue
            if self.text.startswith('}', self.pos):
                self.pos += 1
                return out
            self.fail('物件中缺少逗號或右大括號')

    def arr(self, depth):
        self.pos += 1
        out = []
        self.ws()
        if self.text.startswith(']', self.pos):
            self.pos += 1
            return out
        while True:
            self.ws()
            out.append(self.value(depth + 1))
            self.ws()
            if self.text.startswith(',', self.pos):
                self.pos += 1
                continue
            if self.text.startswith(']', self.pos):
                self.pos += 1
                return out
            self.fail('陣列中缺少逗號或右中括號')

    def string(self):
        t, base = self.text, self.base
        self.pos += 1
        chars, starts, ends = [], [], []
        while True:
            m = _STR_RUN.match(t, self.pos)
            if m:
                chars.append(m.group())
                starts.extend(range(base + m.start(), base + m.end()))
                ends.extend(range(base + m.start() + 1, base + m.end() + 1))
                self.pos = m.end()
            if self.pos >= len(t):
                self.fail('字串沒有結束')
            ch = t[self.pos]
            if ch == '"':
                self.pos += 1
                break
            if ch != '\\':
                self.fail('字串中有未跳脫的控制字元')
            begin = self.pos
            esc = t[self.pos + 1:self.pos + 2]
            if esc in _ESCAPES:
                decoded = _ESCAPES[esc]
                self.pos += 2
            elif esc == 'u':
                cp = self._hex4(self.pos + 2)
                self.pos += 6
                if 0xD800 <= cp <= 0xDBFF and t.startswith('\\u', self.pos):
                    low = self._hex4(self.pos + 2)
                    if 0xDC00 <= low <= 0xDFFF:
                        cp = 0x10000 + ((cp - 0xD800) << 10) + (low - 0xDC00)
                        self.pos += 6
                if 0xD800 <= cp <= 0xDFFF:
                    self.pos = begin
                    self.fail('落單的 surrogate 跳脫')
                decoded = chr(cp)
            else:
                self.fail('不認得的跳脫序列')
            chars.append(decoded)
            starts.append(base + begin)
            ends.append(base + self.pos)
        s = JStr(''.join(chars))
        s.starts, s.ends = starts, ends
        return s

    def _hex4(self, at):
        digits = self.text[at:at + 4]
        if len(digits) != 4 or any(c not in '0123456789abcdefABCDEF' for c in digits):
            self.pos = at - 2
            self.fail('\\u 後面要有 4 個十六進位數字')
        return int(digits, 16)


def parse_json(text, base=0):
    return _JsonParser(text, base).parse()


def _unit_from_jstr(s, tier, **kw):
    return Unit(str(s), s.starts, s.ends, tier, **kw)


def locale_json_units(text, locale, messages_format=False):
    """String leaves of a JSON locale file, keyed by their dotted path."""
    root = parse_json(text)
    units = []
    if messages_format and isinstance(root, dict):
        for key, entry in root.items():
            if isinstance(entry, dict) and isinstance(entry.get('message'), JStr):
                units.append(_unit_from_jstr(entry['message'], 'T1', key=key, locale=locale))
        return units
    stack = [((), root)]
    while stack:
        path, node = stack.pop()
        if isinstance(node, JStr):
            units.append(_unit_from_jstr(node, 'T1', key='.'.join(path) or None, locale=locale))
        elif isinstance(node, dict):
            stack.extend(((path + (k,), v) for k, v in reversed(list(node.items()))))
        elif isinstance(node, list):
            stack.extend(((path + (str(i),), v) for i, v in reversed(list(enumerate(node)))))
    return units


JSONL_FIELDS = {'id', 'text', 'role', 'role_source', 'locale', 'facts'}


def jsonl_units(text):
    """Direct input: one JSON object per line. Blank lines are skipped."""
    units = []
    pos = 0
    for line in re.split(r'(?<=\n)', text):
        body = line.rstrip('\r\n')
        base = pos
        pos += len(line)
        if not body.strip(JSON_WS):
            continue
        item = parse_json(body, base)
        if not isinstance(item, dict):
            raise InputError(base, 'JSONL 的每一行要是 JSON 物件')
        unknown = sorted(set(item) - JSONL_FIELDS)
        if unknown:
            raise InputError(base, 'JSONL 有不認得的欄位：%s' % '、'.join(unknown)[:200])
        if not isinstance(item.get('text'), JStr):
            raise InputError(base, 'JSONL 的每一行要有字串欄位 text')
        key = item.get('id')
        if key is not None and not isinstance(key, str):
            raise InputError(base, 'JSONL 的 id 要是字串')
        role = item.get('role')
        if role is not None and not (isinstance(role, str) and ROLE.match(role)):
            raise InputError(base, 'JSONL 的 role 要是小寫英數與底線（例如 error_message）')
        source = item.get('role_source', 'declared' if role is not None else None)
        if role is None and source is not None:
            raise InputError(base, 'JSONL 寫了 role_source 卻沒有 role')
        if role is not None and source not in ROLE_SOURCES:
            raise InputError(base, 'JSONL 的 role_source 要是 declared、framework、key 或 heuristic')
        locale = item.get('locale')
        if locale is not None and not (isinstance(locale, str) and LOCALE.match(locale)):
            raise InputError(base, 'JSONL 的 locale 格式不對（例如 zh-TW）')
        facts = item.get('facts')
        if facts is not None and not (isinstance(facts, dict) and all(
                FACT.match(k) and (v is None or isinstance(v, (str, bool, int, float)))
                for k, v in facts.items())):
            raise InputError(base, 'JSONL 的 facts 要是「事實名稱 → 字串、數字或布林」的物件')
        units.append(_unit_from_jstr(item['text'], None, key=str(key) if key is not None else None,
                                     locale=locale, role=role, role_source=source))
    return units


# ----------------------------------------------------------------------------- source files

class SourceScan:
    """Collects T3 candidates and ignore directives from one source file."""

    def __init__(self, text):
        self.text = text
        self.units = []
        self.directives = []  # (offset, 'line' | 'next-line', [rule ids])
        self.errors = []      # (offset, message)
        self.log_strings = 0  # CJK literals skipped because they are console.* arguments
        self.muted = 0        # > 0 while lexing the arguments of a console.* call

    def add(self, unit):
        if CJK.search(unit.text):
            if self.muted:
                self.log_strings += 1
            else:
                self.units.append(unit)

    def add_plain(self, start, end):
        seg = self.text[start:end]
        lead = len(seg) - len(seg.lstrip())
        seg = seg.strip()
        if seg:
            self.add(Unit.plain(seg, start + lead, tier='T3', kind='text'))

    def comment(self, start, end):
        for m in DIRECTIVE.finditer(self.text, start, end):
            ids = RULE_ID.findall(m.group(2).split('--')[0])
            if not ids:
                self.errors.append((m.start(), '忽略標記沒有寫規則 ID'))
            else:
                self.directives.append((m.start(), m.group(1), ids))


def _js_string(text, i, end, quote):
    """Decode a quoted JS string starting at text[i] == quote. Returns (Unit or None, next)."""
    chars, starts, ends = [], [], []
    j = i + 1
    while j < end:
        ch = text[j]
        if ch == quote:
            return Unit(''.join(chars), starts, ends, 'T3'), j + 1
        if ch in '\r\n':
            return Unit(''.join(chars), starts, ends, 'T3'), j  # unterminated: stop at the line
        if ch == '\\' and j + 1 < end:
            decoded, k = _js_escape(text, j, end)
            if decoded is not None:
                chars.append(decoded)
                starts.append(j)
                ends.append(k)
            j = k
            continue
        chars.append(ch)
        starts.append(j)
        ends.append(j + 1)
        j += 1
    return Unit(''.join(chars), starts, ends, 'T3'), end


_SIMPLE_JS = {'n': '\n', 't': '\t', 'r': '\r', 'b': '\b', 'f': '\f', 'v': '\v', '0': '\0'}


def _js_escape(text, j, end):
    """Escape at text[j] == '\\'. Returns (decoded or None for a line continuation, next index)."""
    e = text[j + 1]
    if e in '\r\n\u2028\u2029':
        k = j + 2
        if e == '\r' and text.startswith('\n', k):
            k += 1
        return None, k
    if e == 'u':
        if text.startswith('{', j + 2):
            close = text.find('}', j + 3, min(end, j + 12))
            digits = text[j + 3:close] if close > 0 else ''
            if digits and all(c in '0123456789abcdefABCDEF' for c in digits) and int(digits, 16) <= 0x10FFFF:
                return chr(int(digits, 16)), close + 1
        else:
            digits = text[j + 2:j + 6]
            if len(digits) == 4 and all(c in '0123456789abcdefABCDEF' for c in digits):
                cp, k = int(digits, 16), j + 6
                if 0xD800 <= cp <= 0xDBFF and text.startswith('\\u', k):
                    low = text[k + 2:k + 6]
                    if len(low) == 4 and all(c in '0123456789abcdefABCDEF' for c in low) \
                            and 0xDC00 <= int(low, 16) <= 0xDFFF:
                        return chr(0x10000 + ((cp - 0xD800) << 10) + int(low, 16) - 0xDC00), k + 6
                return ('\ufffd' if 0xD800 <= cp <= 0xDFFF else chr(cp)), k
        return 'u', j + 2
    if e == 'x':
        digits = text[j + 2:j + 4]
        if len(digits) == 2 and all(c in '0123456789abcdefABCDEF' for c in digits):
            return chr(int(digits, 16)), j + 4
    return _SIMPLE_JS.get(e, e), j + 2


_REGEX_KEYWORDS = frozenset(('return', 'typeof', 'case', 'do', 'else', 'in', 'of', 'new', 'delete',
                             'void', 'throw', 'yield', 'await', 'instanceof'))
_IDENT = re.compile(r'[A-Za-z0-9_$]')
_IDENT_RUN = re.compile(r'[\w$\u2e80-\u2fdf\u3007\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff'
                        r'\U00020000-\U0003ffff]+')
_SPACES = re.compile(r'[ \t]*')
_DECL_BEFORE = re.compile(r'\b(?:const|let|var|function|class)\s+\Z')
_WORD_BEFORE = re.compile(r'([A-Za-z_$][A-Za-z0-9_$]*)\Z')
# console methods whose arguments go to the developer console. Calls that may reach users
# (alert, toast, throw new Error, ...) are not listed and stay checked.
_CONSOLE_CALL = re.compile(r'console\s*\??\.\s*(?:log|info|warn|error|debug|trace|dir|dirxml|'
                           r'table|group|groupCollapsed|assert|count|timeLog)\s*(?:\?\.\s*)?\(')


def _skip_console_call(scan, i, end):
    """If text[i:] is a console.* call, lex its arguments without collecting them and return the
    index after the closing ')'. Return None when it is not one, or has no closing ')' (then the
    text is lexed as ordinary code, so a broken file cannot hide the rest of itself)."""
    text = scan.text
    if i > 0 and (_IDENT.match(text[i - 1]) or CJK.match(text[i - 1])):
        return None
    m = _CONSOLE_CALL.match(text, i, end)
    if not m:
        return None
    saved = (scan.log_strings, len(scan.directives), len(scan.errors))
    scan.muted += 1
    try:
        close = scan_js(scan, m.end(), end, stop_at_paren=True)
    finally:
        scan.muted -= 1
    if close >= end:
        scan.log_strings = saved[0]
        del scan.directives[saved[1]:]
        del scan.errors[saved[2]:]
        return None
    return close + 1


def scan_js(scan, i, end, stop_at_brace=False, stop_at_paren=False):
    """Lex JavaScript/TypeScript (with JSX) in text[i:end]. With stop_at_brace, return the index
    of the first unmatched '}' (template ${...}, Astro {...}); with stop_at_paren, of the first
    unmatched ')' (console.* arguments); otherwise, or when there is none, return end."""
    text = scan.text
    depth = 0
    parens = 0
    prev = ''           # last significant code character
    prev_end = i        # where the last significant token ended
    seg_start = i       # JSX text may start here (after '>', '}', or a token)
    while i < end:
        ch = text[i]
        if ch in ' \t\r\n\u2028\u2029\ufeff':
            i += 1
            continue
        if text.startswith('//', i):
            stop = len(text)
            for brk in ('\n', '\r'):
                k = text.find(brk, i, end)
                if k >= 0:
                    stop = min(stop, k)
            stop = min(stop, end)
            scan.comment(i, stop)
            i = seg_start = stop
            continue
        if text.startswith('/*', i):
            k = text.find('*/', i + 2, end)
            stop = end if k < 0 else k + 2
            scan.comment(i, stop)
            i = seg_start = stop
            continue
        if ch in '\'"':
            unit, i = _js_string(text, i, end, ch)
            scan.add(unit)
            prev, prev_end, seg_start = '"', i, i
            continue
        if ch == '`':
            i = _js_template(scan, i, end)
            prev, prev_end, seg_start = '"', i, i
            continue
        if ch == '/' and _starts_regex(text, prev, prev_end):
            k = _skip_regex(text, i, end)
            if k is not None:
                i = prev_end = seg_start = k
                prev = '"'
                continue
        if CJK.match(ch):
            word = _IDENT_RUN.match(text, i, end)
            after = _SPACES.match(text, word.end(), end).end()
            if prev == '.' or (prev in ('{', ',') and text.startswith(':', after)) or \
                    _DECL_BEFORE.search(text, max(0, i - 16), i):
                # A Han identifier (obj.名稱, { 名稱: x }, const 名稱 = ...), not JSX text.
                i = prev_end = word.end()
                prev = 'a'
                continue
            start = max(seg_start, _line_start(text, i))
            stop = i
            while stop < end and text[stop] not in '<{}\r\n':
                stop += 1
            scan.add_plain(start, stop)
            i = prev_end = seg_start = stop
            prev = '"'
            continue
        if ch == 'c':
            after = _skip_console_call(scan, i, end)
            if after is not None:
                i = prev_end = seg_start = after
                prev = ')'
                continue
        if ch == '{':
            depth += 1
        elif ch == '}':
            if depth == 0 and stop_at_brace:
                return i
            depth -= 1
        elif ch == '(':
            parens += 1
        elif ch == ')':
            if parens == 0 and stop_at_paren:
                return i
            parens -= 1
        if ch in '>}':
            seg_start = i + 1
        prev, prev_end = ch, i + 1
        i += 1
    return end


def _line_start(text, i):
    return max(text.rfind('\n', 0, i), text.rfind('\r', 0, i)) + 1


def _starts_regex(text, prev, prev_end):
    if prev == '':
        return True
    if prev == '<':
        return False  # JSX closing tag </p>
    if _IDENT.match(prev):
        m = _WORD_BEFORE.search(text, 0, prev_end)
        return bool(m) and m.group(1) in _REGEX_KEYWORDS
    return prev not in ')]}"'


def _skip_regex(text, i, end):
    j, in_class = i + 1, False
    while j < end:
        ch = text[j]
        if ch in '\r\n':
            return None
        if ch == '\\':
            j += 2
            continue
        if in_class:
            in_class = ch != ']'
        elif ch == '[':
            in_class = True
        elif ch == '/':
            j += 1
            while j < end and _IDENT.match(text[j]):
                j += 1
            return j
        j += 1
    return None


def _js_template(scan, i, end):
    """Template literal at text[i] == '`'. The static text is one unit; each ${...} becomes one
    U+FFFC that spans the whole expression, and the expression is lexed for its own strings."""
    text = scan.text
    chars, starts, ends = [], [], []
    j = i + 1
    while j < end:
        ch = text[j]
        if ch == '`':
            j += 1
            break
        if ch == '\\' and j + 1 < end:
            decoded, k = _js_escape(text, j, end)
            if decoded is not None:
                chars.append(decoded)
                starts.append(j)
                ends.append(k)
            j = k
            continue
        if text.startswith('${', j):
            close = scan_js(scan, j + 2, end, stop_at_brace=True)
            k = min(close + 1, end)
            chars.append('\ufffc')
            starts.append(j)
            ends.append(k)
            j = k
            continue
        chars.append(ch)
        starts.append(j)
        ends.append(j + 1)
        j += 1
    scan.add(Unit(''.join(chars), starts, ends, 'T3'))
    return j


_TAG = re.compile(r'<(/?)([A-Za-z][A-Za-z0-9:._-]*)')
_ATTR = re.compile(r'\s*([^\s"\'<>/=]+)(\s*=\s*)?')
# Raw-text blocks. <i18n> is the vue-i18n custom block (JSON or YAML); it is lexed like a script
# so its strings are still checked as T3.
_RAW_TAGS = ('script', 'style', 'i18n')


def scan_markup(scan, kind):
    """HTML, Vue single-file components and Astro components."""
    text = scan.text
    n = len(text)
    i = 0
    if kind == 'astro' and re.match(r'---[ \t]*(\r\n|\r|\n)', text):
        m = re.search(r'(\r\n|\r|\n)---[ \t]*(\r\n|\r|\n|$)', text[3:])
        stop = 3 + m.start() if m else n
        scan_js(scan, 3, stop)
        i = 3 + m.end() if m else n
    text_start = i
    while i < n:
        if text.startswith('<!--', i):
            scan.add_plain(text_start, i)
            k = text.find('-->', i + 4)
            stop = n if k < 0 else k + 3
            scan.comment(i, stop)
            i = text_start = stop
            continue
        m = _TAG.match(text, i)
        if m:
            scan.add_plain(text_start, i)
            i = _scan_tag(scan, m, kind)
            text_start = i
            continue
        if kind == 'vue' and text.startswith('{{', i):
            scan.add_plain(text_start, i)
            k = text.find('}}', i + 2)
            stop = n if k < 0 else k
            scan_js(scan, i + 2, stop)
            i = text_start = min(n, stop + 2)
            continue
        if kind == 'astro' and text[i] == '{':
            scan.add_plain(text_start, i)
            close = scan_js(scan, i + 1, n, stop_at_brace=True)
            i = text_start = min(n, close + 1)
            continue
        i += 1
    scan.add_plain(text_start, n)


def _scan_tag(scan, m, kind):
    text = scan.text
    n = len(text)
    closing, name = m.group(1), m.group(2).lower()
    i = m.end()
    if closing:
        k = text.find('>', i)
        return n if k < 0 else k + 1
    while i < n:
        while i < n and text[i] in ' \t\r\n':
            i += 1
        if i >= n:
            return n
        if text[i] == '>':
            i += 1
            break
        if text.startswith('/>', i):
            return i + 2
        if kind == 'astro' and text[i] == '{':
            close = scan_js(scan, i + 1, n, stop_at_brace=True)
            i = min(n, close + 1)
            continue
        am = _ATTR.match(text, i)
        if not am or am.end() == i:
            i += 1
            continue
        attr = am.group(1)
        i = am.end()
        if not am.group(2):
            continue
        if i < n and text[i] in '"\'':
            quote = text[i]
            k = text.find(quote, i + 1)
            stop = n if k < 0 else k
            if attr.startswith((':', '@', '#', 'v-')):
                scan_js(scan, i + 1, stop)
            else:
                scan.add(Unit.plain(text[i + 1:stop], i + 1, tier='T3', kind='attr'))
            i = min(n, stop + 1)
        elif i < n and text[i] == '{' and kind == 'astro':
            close = scan_js(scan, i + 1, n, stop_at_brace=True)
            i = min(n, close + 1)
        else:
            k = i
            while k < n and text[k] not in ' \t\r\n>':
                k += 1
            scan.add(Unit.plain(text[i:k], i, tier='T3', kind='attr'))
            i = k
    if name in _RAW_TAGS:
        close = re.compile(r'</%s\s*>' % name, re.I).search(text, i)
        stop = close.start() if close else n
        if name != 'style':
            scan_js(scan, i, stop)
        return close.end() if close else n
    return i


def source_scan(text, ext):
    scan = SourceScan(text)
    if ext in ('.vue', '.html', '.htm', '.astro'):
        scan_markup(scan, {'.vue': 'vue', '.astro': 'astro'}.get(ext, 'html'))
    else:
        scan_js(scan, 0, len(text))
    return scan
