# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Command line: formosa-ux check PATH... and formosa-ux self-test.

Exit status (AC-04, schemas-v0.md 3.4): 0 no finding at --fail-on or above; 1 at least one;
2 a settings, input or rule data error. A run with any error is never a pass.
"""

import argparse
import hashlib
import os
import re
import sys

from formosa_ux import __version__, config as cfgmod, report as rep
from formosa_ux.engine import LineIndex, check_text
from formosa_ux.extract import CJK, InputError, jsonl_units, locale_json_units, source_scan
from formosa_ux.resources import ResourceError
from formosa_ux.ruledata import LoadError, Profile, RuleSet, load_profile

SOURCE_EXTS = ('.ts', '.tsx', '.js', '.jsx', '.mjs', '.vue', '.astro', '.html')
# Locale-file formats the preview does not parse. Meeting one is an error, not a pass.
UNSUPPORTED = {'.yml': 'YAML', '.yaml': 'YAML', '.po': 'PO', '.pot': 'PO', '.xml': 'XML',
               '.strings': 'Apple .strings', '.stringsdict': 'Apple .stringsdict',
               '.xcstrings': 'Apple .xcstrings', '.arb': 'ARB', '.properties': '.properties',
               '.toml': 'TOML', '.php': 'PHP', '.resx': 'RESX', '.xlf': 'XLIFF',
               '.xliff': 'XLIFF', '.ftl': 'Fluent', '.csv': 'CSV', '.ini': 'INI'}
LOCALE_SEGMENT = re.compile(r'zh[-_](?:tw|hant)(?:[-_][a-z0-9]+)*\Z', re.I)
MAX_FILE = 16 * 1024 * 1024
# Text formats the preview does not read. When a walked folder has such files containing CJK, the
# text summary says so, so that "no findings" is not read as "everything was checked".
OTHER_TEXT = frozenset(('.md', '.mdx', '.mdoc', '.markdown', '.json', '.txt', '.svelte', '.py',
                        '.rb', '.go', '.java', '.kt', '.swift', '.dart', '.cs', '.liquid',
                        '.njk', '.hbs', '.ejs', '.pug', '.erb', '.twig', '.cjs', '.cts', '.mts'))


def _locale_of(relpath):
    for part in relpath.split('/'):
        stem = part.rsplit('.', 1)[0] if '.' in part else part
        for cand in (part, stem):
            if LOCALE_SEGMENT.match(cand):
                return cand
    return None


def _read_text(path):
    if os.path.islink(path):
        raise InputError(None, '不跟隨符號連結')
    with open(path, 'rb') as fh:
        raw = fh.read(MAX_FILE + 1)
    if len(raw) > MAX_FILE:
        raise InputError(None, '檔案超過 %d MiB，沒有檢查' % (MAX_FILE // 1024 // 1024))
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError as exc:
        raise InputError(None, '不是 UTF-8（第 %d 個位元組）' % exc.start)
    return text[1:] if text.startswith('\ufeff') else text


def classify(relpath, explicit):
    """('json' | 'messages' | 'jsonl' | 'source' | 'unsupported:<name>' | None)."""
    name = relpath.rsplit('/', 1)[-1]
    ext = os.path.splitext(name)[1].lower()
    if ext in SOURCE_EXTS:
        return 'source'
    if ext == '.jsonl':
        return 'jsonl'
    locale = _locale_of(relpath)
    if ext == '.json':
        if name == 'messages.json' and '/_locales/' in '/' + relpath:
            return 'messages'
        return 'json' if (explicit or locale) else None
    if explicit or locale:
        return 'unsupported:' + UNSUPPORTED.get(ext, ext or '沒有副檔名')
    return None


class Run:
    def __init__(self, args):
        self.args = args
        self.errors = []
        self.findings = []
        self.excerpts = {}
        self.counts = dict(files=0, T1=0, T3=0, direct=0, excluded_files=0, excluded_strings=0)
        self.log_strings = 0
        self.suppressed = 0
        self.excluded_dirs = 0
        self.unchecked = {}
        self.root = os.path.abspath(args.root or os.getcwd())
        self.ruleset = self.profile = None
        self.cfg = cfgmod.Config()

    def rel(self, path):
        rel = os.path.relpath(os.path.abspath(path), self.root)
        if rel == '..' or rel.startswith('..' + os.sep) or os.path.isabs(rel):
            return None
        return '.' if rel == '.' else rel.replace(os.sep, '/')

    def error(self, relpath, message, text=None, offset=None):
        where = rep.escape(relpath, 300) if relpath else '（設定）'
        if text is not None and offset is not None:
            where += ':%d:%d' % LineIndex(text).position(offset)
        self.errors.append('%s：%s' % (where, message))

    def setup(self):
        a = self.args
        try:
            cfg_path = a.config or cfgmod.find_config(self.root)
            self.cfg = cfgmod.load_config(cfg_path)
        except cfgmod.ConfigError as exc:
            self.errors.append(str(exc))
        try:
            self.ruleset = RuleSet(a.rules)
        except (LoadError, ResourceError) as exc:
            self.errors.append('規則資料載入失敗：%s' % exc)
        spec, base = a.profile, os.getcwd()
        if spec is None and self.cfg.profile:
            spec, base = self.cfg.profile, os.path.dirname(os.path.abspath(self.cfg.path))
        try:
            self.profile = load_profile(spec or 'formal', base)
        except (LoadError, ResourceError) as exc:
            self.errors.append('profile 載入失敗：%s' % exc)
        self.fail_on = a.fail_on or self.cfg.fail_on or 'error'
        self.disabled = set(self.cfg.disable_rules) | set(a.disable_rule or [])
        if self.ruleset:
            named = set(self.disabled)
            for item in self.cfg.ignore:
                named |= item['rules']
            missing = sorted(r for r in named if r not in self.ruleset.by_id)
            if missing:
                self.errors.append('設定中的規則 ID 不存在：%s' % '、'.join(missing))
        patterns = list(self.cfg.exclude) + list(a.exclude or [])
        if self.cfg.default_excludes and not a.no_default_excludes:
            patterns = list(cfgmod.DEFAULT_EXCLUDES) + patterns
        self.excluder = cfgmod.Excluder(patterns)

    def files(self):
        out = []
        for given in self.args.paths:
            rel = self.rel(given)
            if rel is None:
                self.error(None, '路徑不在根目錄 %s 之下：%s' % (
                    '（--root）' if self.args.root else '（目前目錄）', rep.escape(given, 300)))
                continue
            if os.path.islink(given):
                self.error(rel, '不跟隨符號連結')
            elif os.path.isfile(given):
                out.append((rel, os.path.abspath(given), classify(rel, True)))
            elif os.path.isdir(given):
                out.extend(self.walk(os.path.abspath(given), rel))
            else:
                self.error(rel, '路徑不存在')
        seen, unique = set(), []
        for item in out:
            if item[0] not in seen:
                seen.add(item[0])
                unique.append(item)
        return unique

    def walk(self, top, top_rel):
        # A folder named on the command line is checked even when it matches an exclude pattern
        # itself (for example `check tests`); patterns still apply below it.
        if top_rel != '.' and self.excluder.matches(top_rel):
            cut = len(top_rel) + 1

            def excluded(rel):
                return self.excluder.matches(rel[cut:])
        else:
            excluded = self.excluder.matches
        found = []
        for dirpath, dirnames, filenames in os.walk(top):
            here = self.rel(dirpath)
            keep = []
            for d in sorted(dirnames):
                sub = d if here == '.' else here + '/' + d
                if os.path.islink(os.path.join(dirpath, d)):
                    continue
                if excluded(sub):
                    self.excluded_dirs += 1
                    continue
                keep.append(d)
            dirnames[:] = keep
            for f in sorted(filenames):
                rel = f if here == '.' else here + '/' + f
                full = os.path.join(dirpath, f)
                if os.path.islink(full):
                    continue
                kind = classify(rel, False)
                if kind is None:
                    if not excluded(rel):
                        self.note_unchecked(rel, full)
                    continue
                if excluded(rel):
                    self.counts['excluded_files'] += 1
                    continue
                found.append((rel, full, kind))
        return found

    def note_unchecked(self, rel, full):
        ext = os.path.splitext(rel)[1].lower()
        if ext not in OTHER_TEXT:
            return
        try:
            if os.path.getsize(full) > MAX_FILE:
                return
            with open(full, 'rb') as fh:
                text = fh.read().decode('utf-8', 'replace')
        except OSError:
            return
        if CJK.search(text):
            self.unchecked[ext] = self.unchecked.get(ext, 0) + 1

    def check_file(self, rel, full, kind):
        if kind.startswith('unsupported:'):
            self.error(rel, '不支援的格式（%s），沒有檢查。預覽版只讀 JSON、JSONL 與 %s；'
                            '確定不需要檢查時，把它加進 exclude' % (kind.split(':', 1)[1],
                                                               ' '.join(SOURCE_EXTS)))
            return
        try:
            text = _read_text(full)
        except OSError as exc:
            self.error(rel, '無法讀取：%s' % (exc.strerror or exc))
            return
        except InputError as exc:
            self.error(rel, exc.message)
            return
        directives = {}
        try:
            if kind in ('json', 'messages'):
                units = locale_json_units(text, _locale_of(rel), kind == 'messages')
                self.counts['T1'] += len(units)
            elif kind == 'jsonl':
                units = jsonl_units(text)
                self.counts['direct'] += len(units)
            else:
                scan = source_scan(text, os.path.splitext(rel)[1].lower())
                units = scan.units
                for offset, message in scan.errors:
                    self.error(rel, message, text, offset)
                index = LineIndex(text)
                for offset, mode, ids in scan.directives:
                    line = index.line_of(offset) + (1 if mode == 'next-line' else 0)
                    directives.setdefault(line, set()).update(ids)
                self.counts['T3'] += len(units)
                self.log_strings += scan.log_strings
        except InputError as exc:
            self.error(rel, exc.message, text, exc.offset)
            return
        self.counts['files'] += 1
        index = LineIndex(text)
        path = rep.escape(rel, 4096)
        ignores = [i for i in self.cfg.ignore if i['path'] == rel]
        for unit in units:
            if unit.role in ('user_content', 'code') and unit.role_source in ('declared', 'framework'):
                self.counts['excluded_strings'] += 1
                continue
            for result in check_text(self.ruleset, self.profile, unit.text, unit.role,
                                     unit.role_source, unit.tier, self.disabled):
                finding = rep.make_finding(result, unit, path, index)
                if finding['ruleId'] in directives.get(finding['line'], ()) or any(
                        finding['ruleId'] in i['rules']
                        and (i['key'] is None or i['key'] == unit.key)
                        and (i['line'] is None or i['line'] == finding['line'])
                        for i in ignores):
                    self.suppressed += 1
                    continue
                self.findings.append(finding)
                self.excerpts[id(finding)] = rep.quote(unit.text[result.start:result.end])

    def run(self):
        self.setup()
        if not self.errors:
            items = self.files()
            if not items and not self.errors:
                self.error(None, '指定的路徑中沒有可以檢查的檔案（%s）' % '、'.join(
                    rep.escape(p, 200) for p in self.args.paths))
            for rel, full, kind in items:
                self.check_file(rel, full, kind)
        if self.ruleset:
            version, sha = self.ruleset.version, self.ruleset.sha256
        else:
            version, sha = '0.0.0', hashlib.sha256(b'').hexdigest()
        report = rep.build(version, sha, self.profile, self.counts,
                           self.findings if self.ruleset else [], self.fail_on, self.errors)
        notes = {'rules': len(self.ruleset.rules) if self.ruleset else 0,
                 'suppressed': self.suppressed, 'excluded_dirs': self.excluded_dirs,
                 'log_strings': self.log_strings,
                 'unchecked': sorted(self.unchecked.items()), 'disabled': sorted(self.disabled)}
        return report, rep.to_text(report, self.excerpts, notes)


def cmd_check(args):
    report, text = Run(args).run()
    data = rep.to_json(report)
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(data)
        except OSError as exc:
            sys.stderr.write('無法寫入報告：%s\n' % (exc.strerror or exc))
            return 2
    out = data if args.format == 'json' else text
    sys.stdout.buffer.write(out.encode('utf-8'))
    sys.stdout.flush()
    return report['exit']['code']


class _OneRule:
    def __init__(self, rule):
        self.rules, self.groups = [rule], []


def cmd_self_test(args):
    """Run every example in the rule data through the engine (ADR 0002 point 4)."""
    try:
        ruleset = RuleSet(args.rules)
    except (LoadError, ResourceError) as exc:
        sys.stdout.write('規則資料載入失敗：%s\n' % rep.escape(str(exc), 500))
        return 2
    total = bad = isolated_bad = 0
    lines = []
    for rule in ruleset.rules:
        for n, ex in enumerate(rule.raw['examples']):
            total += 1
            role = ex.get('role')
            source = ex.get('role_source', 'declared') if role is not None else None
            profile = Profile.from_values(ex.get('profile'))
            got = [r for r in check_text(ruleset, profile, ex['text'], role, source)
                   if r.rule.id == rule.id]
            alone = check_text(_OneRule(rule), profile, ex['text'], role, source)
            want = ex['expect']
            sev = ex.get('severity')
            ok = (bool(got) == (want == 'flag')) and (
                sev is None or {r.severity for r in got} == {sev})
            ok_alone = (bool(alone) == (want == 'flag'))
            total_ok = '符合' if ok else '不符'
            if not ok:
                bad += 1
            if not ok_alone:
                isolated_bad += 1
            if not ok or not ok_alone or args.verbose:
                lines.append('%s %s examples[%d] %s expect=%s%s 實際=%s（單獨執行：%s）' % (
                    total_ok, rule.id, n, ex['kind'], want, '/' + sev if sev else '',
                    ','.join(sorted({r.severity for r in got})) or 'pass',
                    ','.join(sorted({r.severity for r in alone})) or 'pass'))
    lines.append('%d 個範例：%d 個符合、%d 個不符；單獨執行各條規則時不符 %d 個。' % (
        total, total - bad, bad, isolated_bad))
    sys.stdout.write('\n'.join(lines) + '\n')
    return 1 if bad or isolated_bad else 0


def build_parser():
    p = argparse.ArgumentParser(
        prog='formosa-ux',
        description='Formosa UX 預覽版：檢查 zh-TW 產品介面文字（離線、確定性）。')
    p.add_argument('--version', action='version', version='formosa-ux ' + __version__)
    sub = p.add_subparsers(dest='command', required=True)
    c = sub.add_parser('check', help='檢查語系檔、JSONL 與原始碼中的字串')
    c.add_argument('paths', nargs='+', metavar='PATH', help='檔案或目錄')
    c.add_argument('--format', choices=('text', 'json'), default='text',
                   help='標準輸出的格式（預設 text）')
    c.add_argument('--output', metavar='FILE', help='另外把 JSON 報告寫到 FILE')
    c.add_argument('--fail-on', choices=('error', 'warning', 'info'),
                   help='達到這個嚴重度就以結束碼 1 結束（預設 error）')
    c.add_argument('--profile', metavar='ID|FILE', help='profile：內附的 id（formal）或 profile 檔')
    c.add_argument('--config', metavar='FILE', help='設定檔（預設為根目錄的 .formosa-ux.json）')
    c.add_argument('--root', metavar='DIR', help='報告中路徑的根目錄（預設為目前目錄）')
    c.add_argument('--exclude', action='append', metavar='GLOB', help='再排除的路徑樣式，可重複')
    c.add_argument('--no-default-excludes', action='store_true', help='不用預設的排除路徑')
    c.add_argument('--disable-rule', action='append', metavar='RULE_ID', help='停用規則，可重複')
    c.add_argument('--rules', metavar='FILE', help=argparse.SUPPRESS)
    c.set_defaults(func=cmd_check)
    t = sub.add_parser('self-test', help='用規則資料中的範例測試引擎')
    t.add_argument('--verbose', action='store_true', help='每個範例都列出')
    t.add_argument('--rules', metavar='FILE', help=argparse.SUPPRESS)
    t.set_defaults(func=cmd_self_test)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if getattr(args, 'disable_rule', None):
        bad = [r for r in args.disable_rule if not cfgmod.RULE_ID.match(r)]
        if bad:
            build_parser().error('--disable-rule 要是規則 ID：%s' % rep.escape(bad[0], 100))
    return args.func(args)
