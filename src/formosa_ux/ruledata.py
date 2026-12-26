# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Load and check rule data, charsets and profiles.

Everything a finding says (rule ID, severity, layer, message, fix class) comes from the data
files; this module only knows how to run four detection types (charset, term, pattern, profile). A rule
it cannot run is a load error, never a silent skip (AC-04).
"""

import hashlib
import os

from formosa_ux import resources

SEVERITY_RANK = {'info': 0, 'warning': 1, 'error': 2}
FIX_ORDER = ['safe_autofix', 'suggest', 'semantic_review', 'human_confirm', 'do_not_modify']
ROLE_SOURCE_RANK = {'heuristic': 0, 'key': 1, 'framework': 2, 'declared': 3}
SWITCHES = ['address', 'please', 'colon', 'exclamation', 'zhi', 'confirm_title_question',
            'cjk_latin_space', 'generic_cta']
# Roles that are never checked (phase2-first-rules.md section 4).
NON_PRODUCT_ROLES = frozenset({'user_content', 'code'})
COLONS = {'halfwidth_colon': (':', '：'), 'fullwidth_colon': ('：', ':')}
SENTENCE_ENDS = frozenset('。？?')
# Quotation and title marks whose content the term and pattern detectors can skip
# (tone-rules.md 3.2, china-terms.md 3.2).
QUOTE_PAIRS = {'「': '」', '『': '』', '“': '”', '《': '》', '〈': '〉'}
# Sentence breaks for skip_sentence_with: wider than SENTENCE_ENDS on purpose.
CLAUSE_ENDS = frozenset('。？?！!；;\n\r')


class LoadError(Exception):
    """Rule data, a charset or a profile that cannot be used. Exit status 2."""


def stricter_fix(a, b):
    return a if FIX_ORDER.index(a) >= FIX_ORDER.index(b) else b


def is_han(ch):
    cp = ord(ch)
    return (0x3400 <= cp <= 0x4DBF or 0x4E00 <= cp <= 0x9FFF or 0xF900 <= cp <= 0xFAFF
            or 0x20000 <= cp <= 0x3FFFF or cp == 0x3007)


def _read(path, what):
    vs = resources.validator_module()
    try:
        if os.path.islink(path):
            raise vs.Invalid('不跟隨符號連結')
        with open(path, 'rb') as fh:
            raw = fh.read(vs.MAX_BYTES + 1)
        if len(raw) > vs.MAX_BYTES:
            raise vs.Invalid('檔案超過 %d 位元組' % vs.MAX_BYTES)
        return raw, vs.parse_json(raw)
    except OSError as exc:
        raise LoadError('%s無法讀取：%s' % (what, exc.strerror or exc))
    except vs.Invalid as exc:
        raise LoadError('%s不是嚴格的 JSON：%s' % (what, exc))


def _schema_check(name, value, what):
    errors = resources.schema_validator(name).errors(value)
    if errors:
        keyword, where, message = errors[0]
        more = '（另有 %d 個錯誤）' % (len(errors) - 1) if len(errors) > 1 else ''
        raise LoadError('%s不符合 %s schema：%s %s %s%s' % (
            what, name, where or '/', keyword, message, more))


class Hit:
    __slots__ = ('start', 'end', 'suggestion', 'fix', 'review')

    def __init__(self, start, end, suggestion, fix, review):
        self.start, self.end, self.suggestion, self.fix, self.review = \
            start, end, suggestion, fix, review


# ----------------------------------------------------------------------------- detectors

class CharsetDetector:
    def __init__(self, rule_id, params, root):
        rel = params.get('charset_file')
        name = params.get('charset')
        if not isinstance(rel, str) or not isinstance(name, str):
            raise LoadError('%s 的 detection.params 要有 charset 與 charset_file' % rule_id)
        parts = rel.split('/')
        if rel.startswith('/') or any(p in ('', '.', '..') for p in parts):
            raise LoadError('%s 的 charset_file 不是 repo 內的相對路徑' % rule_id)
        path = os.path.join(root, *parts)
        raw, table = _read(path, '字集檔 %s ' % rel)
        self.sha256 = hashlib.sha256(raw).hexdigest()
        if not isinstance(table, dict) or table.get('charset') != name:
            raise LoadError('字集檔 %s 的 charset 不是 %s' % (rel, name))
        if rule_id not in (table.get('rules') or []):
            raise LoadError('字集檔 %s 沒有列出規則 %s' % (rel, rule_id))
        chars = table.get('chars')
        if not isinstance(chars, list):
            raise LoadError('字集檔 %s 沒有 chars 清單' % rel)
        self.map = {}
        order = []
        for item in chars:
            ch = item.get('char') if isinstance(item, dict) else None
            targets = item.get('targets') if isinstance(item, dict) else None
            in_big5 = item.get('targets_in_big5') if isinstance(item, dict) else None
            ok = (isinstance(ch, str) and len(ch) == 1 and item.get('cp') == 'U+%04X' % ord(ch)
                  and isinstance(targets, list)
                  and all(isinstance(t, str) and len(t) == 1 for t in targets)
                  and (in_big5 is None or (isinstance(in_big5, list) and len(in_big5) == len(targets)
                                           and all(isinstance(b, bool) for b in in_big5))))
            if not ok or ch in self.map:
                raise LoadError(('字集檔 %s 有格式不對或重複的字：%r' % (rel, item))[:300])
            self.map[ch] = (targets, in_big5)
            order.append(ch)
        if table.get('count') != len(order):
            raise LoadError('字集檔 %s 的 count 與 chars 的數目不同' % rel)
        digest = hashlib.sha256(''.join(order).encode('utf-8')).hexdigest()
        if table.get('chars_sha256') != digest:
            raise LoadError('字集檔 %s 的 chars_sha256 與內容不符' % rel)
        self.ranges = []
        for rng in table.get('ranges') or []:
            try:
                lo, hi = int(rng['first'][2:], 16), int(rng['last'][2:], 16)
            except (KeyError, TypeError, ValueError):
                raise LoadError('字集檔 %s 的 ranges 格式不對' % rel)
            if not (rng['first'].startswith('U+') and rng['last'].startswith('U+') and lo <= hi):
                raise LoadError('字集檔 %s 的 ranges 格式不對' % rel)
            self.ranges.append((lo, hi))

    def hits(self, text, _value):
        out = []
        for i, ch in enumerate(text):
            entry = self.map.get(ch)
            if entry is not None:
                targets, in_big5 = entry
                if len(targets) == 1:
                    # Owner decision 2026-12-17 (charsets-unihan.md section 6, item 1): a single
                    # target outside Big5 is only a suggestion, never an automatic fix.
                    safe = in_big5 is None or in_big5[0]
                    fix = 'safe_autofix' if safe else 'suggest'
                    out.append(Hit(i, i + 1, targets[0], fix, not safe))
                else:
                    out.append(Hit(i, i + 1, None, 'suggest', True))
            elif self.ranges and any(lo <= ord(ch) <= hi for lo, hi in self.ranges):
                # Radicals are flagged only, not replaced (same decision, item 2).
                out.append(Hit(i, i + 1, None, 'suggest', True))
        return out


class TermDetector:
    """Literal terms with a suggestion each (phase2-first-rules.md; china-terms.md section 3.2).

    terms: term -> suggested wording; longest first, no overlaps.
    protect: no hit that overlaps one of these longer words (Taiwan word-boundary guard).
    skip_quoted: no hit inside 「」『』“”《》〈〉, the same pairs as the pattern detector.
    """

    def __init__(self, rule_id, params):
        terms, protect = params.get('terms'), params.get('protect', [])
        if not (isinstance(terms, dict) and terms and all(
                isinstance(k, str) and k and isinstance(v, str) for k, v in terms.items())):
            raise LoadError('%s 的 detection.params.terms 要是非空的「詞 → 建議」對照' % rule_id)
        if not (isinstance(protect, list) and all(isinstance(p, str) and p for p in protect)):
            raise LoadError('%s 的 detection.params.protect 要是字串清單' % rule_id)
        if not isinstance(params.get('skip_quoted', False), bool):
            raise LoadError('%s 的 detection.params.skip_quoted 要是 true 或 false' % rule_id)
        unknown = set(params) - {'terms', 'protect', 'skip_quoted'}
        if unknown:
            raise LoadError('%s 的 detection.params 有不認得的欄位：%s' % (rule_id, sorted(unknown)))
        self.terms = sorted(terms.items(), key=lambda kv: (-len(kv[0]), kv[0]))
        self.protect = protect
        self.skip_quoted = params.get('skip_quoted', False)

    def hits(self, text, _value):
        guarded = _spans(text, self.protect)
        if self.skip_quoted:
            guarded += _quoted_spans(text)
        out = []
        i = 0
        while i < len(text):
            for term, prefer in self.terms:
                if text.startswith(term, i):
                    end = i + len(term)
                    if not any(s < end and i < e for s, e in guarded):
                        out.append(Hit(i, end, prefer, 'suggest', True))
                        i = end - 1
                    break
            i += 1
        return out


def _spans(text, words):
    spans = []
    for word in words:
        start = text.find(word)
        while start >= 0:
            spans.append((start, start + len(word)))
            start = text.find(word, start + 1)
    return spans


def _str_list(value):
    return isinstance(value, list) and all(isinstance(v, str) and v for v in value)


def _quoted_spans(text):
    """Spans strictly inside a quotation or title mark pair, outermost pairs only."""
    spans = []
    i = 0
    while i < len(text):
        close = QUOTE_PAIRS.get(text[i])
        if close is not None:
            end = text.find(close, i + 1)
            if end > i:
                spans.append((i + 1, end))
                i = end
        i += 1
    return spans


def _clause_of(text, pos):
    start = pos
    while start > 0 and text[start - 1] not in CLAUSE_ENDS:
        start -= 1
    end = pos
    while end < len(text) and text[end] not in CLAUSE_ENDS:
        end += 1
    return text[start:end]


class PatternDetector:
    """Literal phrases, no regular expressions (tone-rules.md section 3.2).

    phrases: flag each occurrence (longest first, no overlaps).
    followed_by, skip_chars: only flag a phrase when, after any characters from skip_chars, the
    text continues with one of followed_by; the hit then covers both.
    protect: no hit that overlaps one of these longer phrases.
    skip_quoted: no hit inside 「」『』“”《》〈〉.
    skip_sentence_with: no hit in a clause (split at 。？！；? ! ; and line breaks) that contains
    one of these phrases, for negations and disclaimers.
    """

    PARAMS = {'phrases', 'followed_by', 'skip_chars', 'protect', 'skip_quoted',
              'skip_sentence_with'}

    def __init__(self, rule_id, params):
        unknown = set(params) - self.PARAMS
        if unknown:
            raise LoadError('%s 的 detection.params 有不認得的欄位：%s' % (rule_id, sorted(unknown)))
        phrases = params.get('phrases')
        if not (_str_list(phrases) and phrases):
            raise LoadError('%s 的 detection.params.phrases 要是非空的字串清單' % rule_id)
        follow = params.get('followed_by')
        if follow is not None and not (_str_list(follow) and follow):
            raise LoadError('%s 的 detection.params.followed_by 要是非空的字串清單' % rule_id)
        skip_chars = params.get('skip_chars', '')
        if not isinstance(skip_chars, str) or (skip_chars and follow is None):
            raise LoadError('%s 的 skip_chars 要是字串，而且只能和 followed_by 一起用' % rule_id)
        for name in ('protect', 'skip_sentence_with'):
            if not _str_list(params.get(name, [])):
                raise LoadError('%s 的 detection.params.%s 要是字串清單' % (rule_id, name))
        if not isinstance(params.get('skip_quoted', False), bool):
            raise LoadError('%s 的 detection.params.skip_quoted 要是 true 或 false' % rule_id)
        self.phrases = sorted(set(phrases), key=lambda p: (-len(p), p))
        self.follow = sorted(set(follow), key=lambda p: (-len(p), p)) if follow else None
        self.skip_chars = frozenset(skip_chars)
        self.protect = params.get('protect', [])
        self.skip_quoted = params.get('skip_quoted', False)
        self.sentence_guards = params.get('skip_sentence_with', [])

    def _end(self, text, end):
        if self.follow is None:
            return end
        while end < len(text) and text[end] in self.skip_chars:
            end += 1
        for word in self.follow:
            if text.startswith(word, end):
                return end + len(word)
        return None

    def hits(self, text, _value):
        guarded = _spans(text, self.protect)
        if self.skip_quoted:
            guarded += _quoted_spans(text)
        out = []
        i = 0
        while i < len(text):
            for phrase in self.phrases:
                if text.startswith(phrase, i):
                    end = self._end(text, i + len(phrase))
                    if end is None:
                        continue
                    clause = _clause_of(text, i)
                    if not any(s < i + len(phrase) and i < e for s, e in guarded) and \
                            not any(g in clause for g in self.sentence_guards):
                        out.append(Hit(i, end, None, 'suggest', True))
                        i = end - 1
                    break
            i += 1
        return out


class AddressDetector:
    def __init__(self, rule_id, params, values):
        compounds = params.get('exclude_compounds', [])
        if not (isinstance(compounds, list) and all(isinstance(c, str) and c for c in compounds)):
            raise LoadError('%s 的 exclude_compounds 要是字串清單' % rule_id)
        self.compounds = compounds
        self.flags = {}
        for value, spec in values.items():
            if spec['action'] != 'check':
                continue
            flag = (spec.get('params') or {}).get('flag')
            if not (isinstance(flag, list) and flag and all(f in ('你', '您') for f in flag)):
                raise LoadError('%s 的 %s 值要以 params.flag 列出「你」或「您」' % (rule_id, value))
            self.flags[value] = flag

    def hits(self, text, value):
        flags = self.flags[value]
        guarded = _spans(text, self.compounds)
        suggestion = value if value in ('你', '您') else None
        out = []
        for i, ch in enumerate(text):
            if ch in flags and not any(s <= i < e for s, e in guarded):
                out.append(Hit(i, i + 1, suggestion, 'suggest', True))
        return out


class PleaseDetector:
    def __init__(self, rule_id, params, values):
        verbs = params.get('verbs')
        if params.get('target') != 'sentence_start' or not (
                isinstance(verbs, list) and verbs and all(isinstance(v, str) and v for v in verbs)):
            raise LoadError('%s 的 detection.params 要有 target: sentence_start 與 verbs' % rule_id)
        self.verbs = sorted(verbs, key=lambda v: (-len(v), v))
        self.modes = {}
        for value, spec in values.items():
            if spec['action'] != 'check':
                continue
            flag = (spec.get('params') or {}).get('flag')
            if flag not in ('missing_please', 'leading_please'):
                raise LoadError('%s 的 %s 值的 params.flag 不認得' % (rule_id, value))
            self.modes[value] = flag

    def _starts(self, text):
        pos = 0
        while pos < len(text):
            while pos < len(text) and text[pos].isspace():
                pos += 1
            if pos < len(text):
                yield pos
            ends = [i for i in (text.find(c, pos) for c in SENTENCE_ENDS) if i >= 0]
            if not ends:
                return
            pos = min(ends) + 1

    def _verb(self, text, pos):
        for verb in self.verbs:
            if text.startswith(verb, pos):
                return verb
        return None

    def hits(self, text, value):
        mode = self.modes[value]
        out = []
        for pos in self._starts(text):
            if mode == 'missing_please':
                verb = self._verb(text, pos)
                if verb:
                    out.append(Hit(pos, pos + len(verb), '請' + verb, 'suggest', True))
            elif text.startswith('請', pos):
                verb = self._verb(text, pos + 1)
                if verb:
                    out.append(Hit(pos, pos + 1 + len(verb), verb, 'suggest', True))
        return out


class ColonDetector:
    def __init__(self, rule_id, params, values):
        self.target = params.get('target')
        if self.target not in ('label_colon', 'colon_after_han') or set(params) != {'target'}:
            raise LoadError('%s 的 detection.params.target 不認得' % rule_id)
        self.modes = {}
        for value, spec in values.items():
            if spec['action'] != 'check':
                continue
            flag = (spec.get('params') or {}).get('flag')
            if flag not in COLONS:
                raise LoadError('%s 的 %s 值的 params.flag 不認得' % (rule_id, value))
            self.modes[value] = COLONS[flag]

    def hits(self, text, value):
        bad, good = self.modes[value]
        if self.target == 'label_colon':
            end = len(text.rstrip())
            if end and text[end - 1] == bad:
                return [Hit(end - 1, end, good, 'safe_autofix', False)]
            return []
        return [Hit(i, i + 1, good, 'safe_autofix', False)
                for i, ch in enumerate(text) if ch == bad and i > 0 and is_han(text[i - 1])]


# ----------------------------------------------------------------------------- rules

class Rule:
    def __init__(self, raw, root):
        self.raw = raw
        self.id = raw['id']
        self.layer = raw['layer']
        self.severity = raw['severity']
        self.message = raw['message']
        self.roles = raw['roles']
        self.when_role_unknown = raw['when_role_unknown']
        self.min_role_source = raw['min_role_source']
        self.fix_class = raw['fix_class']
        self.switch = None
        self.value_messages = {}
        self.value_actions = {}
        if raw['needs_facts']:
            raise LoadError('%s 需要情境事實，預覽版的引擎不支援' % self.id)
        detection = raw['detection']
        kind, params = detection['type'], detection.get('params') or {}
        if kind == 'charset':
            self.detector = CharsetDetector(self.id, params, root)
        elif kind == 'term':
            self.detector = TermDetector(self.id, params)
        elif kind == 'pattern':
            self.detector = PatternDetector(self.id, params)
        elif kind == 'profile':
            binding = raw['profile']
            self.switch = binding['switch']
            values = binding['values']
            for value, spec in values.items():
                self.value_actions[value] = spec['action']
                self.value_messages[value] = spec.get('message') or self.message
            makers = {'address': AddressDetector, 'please': PleaseDetector, 'colon': ColonDetector}
            if self.switch not in makers:
                raise LoadError('%s 用的開關 %s 預覽版的引擎不支援' % (self.id, self.switch))
            self.detector = makers[self.switch](self.id, params, values)
        else:
            raise LoadError('%s 的偵測方式 %s 預覽版的引擎不支援' % (self.id, kind))


class RuleSet:
    def __init__(self, path=None):
        path = path or os.path.join(resources.data_root(), resources.RULES_FILE)
        # charset_file is relative to the repository root that holds data/rules/.
        root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(path))))
        raw, data = _read(path, '規則資料 ')
        _schema_check('rules', data, '規則資料')
        self.sha256 = hashlib.sha256(raw).hexdigest()
        self.version = data['rule_data_version']
        self.rules = []
        self.by_id = {}
        for item in data['rules']:
            if item['id'] in self.by_id:
                raise LoadError('規則 ID 重複：%s' % item['id'])
            rule = Rule(item, root)
            self.rules.append(rule)
            self.by_id[rule.id] = rule
        self.groups = data.get('first_check_only') or []
        seen = set()
        for group in self.groups:
            for i, rid in enumerate(group):
                if rid not in self.by_id:
                    raise LoadError('first_check_only 的 %s 不在規則中' % rid)
                if rid in seen:
                    raise LoadError('%s 出現在兩個 first_check_only 組' % rid)
                seen.add(rid)
                for earlier in group[:i]:
                    if SEVERITY_RANK[self.by_id[rid].severity] > \
                            SEVERITY_RANK[self.by_id[earlier].severity]:
                        raise LoadError('first_check_only 組內 %s 的嚴重度高於前面的 %s' % (
                            rid, earlier))


# ----------------------------------------------------------------------------- profiles

class Profile:
    def __init__(self, pid, extends, switches):
        self.id = pid
        self.extends = extends
        self.switches = switches  # name -> {'status': ..., 'value': ...}

    def value(self, switch):
        state = self.switches[switch]
        return state['value'] if state['status'] == 'decided' else None

    @classmethod
    def from_values(cls, values, pid='example'):
        """All switches pending except the given decided values (used by the self-test)."""
        switches = {name: {'status': 'pending', 'value': None} for name in SWITCHES}
        for name, value in (values or {}).items():
            switches[name] = {'status': 'decided', 'value': value}
        return cls(pid, None, switches)


def shipped_profile_ids():
    folder = os.path.join(resources.data_root(), resources.PROFILES_DIR)
    return sorted(name[:-5] for name in os.listdir(folder) if name.endswith('.json'))


def _load_profile_file(path, what):
    _raw, data = _read(path, what)
    _schema_check('profile', data, what)
    return data


def load_profile(spec, base_dir='.'):
    """spec is a shipped profile id (for example formal) or a path to a profile JSON file."""
    folder = os.path.join(resources.data_root(), resources.PROFILES_DIR)
    if spec in shipped_profile_ids():
        data = _load_profile_file(os.path.join(folder, spec + '.json'), 'profile %s ' % spec)
    else:
        path = spec if os.path.isabs(spec) else os.path.join(base_dir, spec)
        if not os.path.isfile(path):
            raise LoadError('找不到 profile：%s（內附的有 %s，或給 profile 檔的路徑）' % (
                spec, '、'.join(shipped_profile_ids())))
        data = _load_profile_file(path, 'profile 檔 ')
    switches = {}
    if data['extends'] is not None:
        if data['extends'] not in shipped_profile_ids():
            raise LoadError('profile %s 延伸的 %s 不是內附的基礎 profile' % (data['id'], data['extends']))
        base = _load_profile_file(os.path.join(folder, data['extends'] + '.json'),
                                  'profile %s ' % data['extends'])
        if base['extends'] is not None:
            raise LoadError('profile 只能延伸一層：%s 本身也延伸別的 profile' % data['extends'])
        merged = dict(base['switches'])
        merged.update(data['switches'])
    else:
        merged = data['switches']
    for name in SWITCHES:
        state = merged.get(name)
        if state is None:
            raise LoadError('profile %s 缺少開關 %s' % (data['id'], name))
        switches[name] = {'status': state['status'], 'value': state.get('value')}
    return Profile(data['id'], data['extends'], switches)
