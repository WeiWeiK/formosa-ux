# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Build the JSON report (schemas/report.schema.json) and the human-readable text.

Values that come from the scanned repository (paths, keys, quoted text) are untrusted: control
characters, U+2028/U+2029 and bidi controls become a visible \\uXXXX, and long values are cut
(schemas-v0.md section 8, AC-14). The report never carries the scanned string itself.
"""

import json
import re

from formosa_ux import report_version
from formosa_ux.ruledata import SEVERITY_RANK, SWITCHES

SCHEMA_VERSION = '0.2.0'
UNSAFE = re.compile('[\x00-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069]')
LAYERS = ['character', 'lexical', 'role', 'missing_info', 'profile']
FIXES = ['safe_autofix', 'suggest', 'semantic_review', 'human_confirm', 'do_not_modify']
LABELS = {'error': '錯誤', 'warning': '警告', 'info': '提示'}
STATUS = {0: 'no_blocking_findings', 1: 'blocking_findings', 2: 'run_error'}
MAX_ERRORS = 50


def escape(value, limit=None):
    out = UNSAFE.sub(lambda m: '\\u%04x' % ord(m.group()), value)
    if limit is not None and len(out) > limit:
        out = out[:limit - 1] + '…'
    return out


def quote(value, limit=20):
    """A short, escaped excerpt for the terminal; never used in the JSON report."""
    if len(value) > limit:
        value = value[:limit - 1] + '…'
    return escape(value)


def make_finding(result, unit, path, index):
    rule = result.rule
    start, end = unit.span(result.start, result.end)
    line, column = index.position(start)
    end_line, end_column = index.position(end)
    suggestion, fix, review = result.suggestion, result.fix, result.review
    if suggestion is not None and (UNSAFE.search(suggestion) or len(suggestion) > 500):
        suggestion = None
    if suggestion is None and fix == 'safe_autofix':
        fix, review = 'suggest', True
    if suggestion is None and fix == 'suggest':
        review = True
    return {
        'ruleId': rule.id,
        'severity': result.severity,
        'layer': rule.layer,
        'path': path,
        'line': line,
        'column': column,
        'endLine': end_line,
        'endColumn': end_column,
        'key': escape(unit.key, 256) if unit.key is not None else None,
        'locale': unit.locale,
        'tier': unit.tier,
        'message': escape(result.message, 500),
        'suggestion': suggestion,
        'fixClass': fix,
        'needsHumanReview': review,
        'fingerprint': None,
        'role': result.role,
        'roleSource': result.role_source,
        'profileSwitch': ({'switch': rule.switch, 'value': result.switch_value}
                          if rule.layer == 'profile' else None),
        'facts': None,
    }


def sort_key(f):
    return (f['path'] or '', f['line'] or 0, f['column'] or 0, f['endLine'] or 0,
            f['endColumn'] or 0, f['ruleId'], f['key'] or '')


def exit_code(findings, fail_on, errors):
    if errors:
        return 2
    gate = SEVERITY_RANK[fail_on]
    return 1 if any(SEVERITY_RANK[f['severity']] >= gate for f in findings) else 0


def clip_errors(errors):
    clipped = [escape(e, 500) for e in errors]
    if len(clipped) > MAX_ERRORS:
        extra = len(clipped) - (MAX_ERRORS - 1)
        clipped = clipped[:MAX_ERRORS - 1] + ['另有 %d 筆錯誤沒有列出' % extra]
    return clipped


def build(rule_version, rule_sha, profile, counts, findings, fail_on, errors):
    findings = sorted(findings, key=sort_key)
    code = exit_code(findings, fail_on, errors)
    switches = {}
    for name in SWITCHES:
        state = profile.switches[name] if profile else {'status': 'pending', 'value': None}
        switches[name] = {'status': state['status'],
                          'value': state['value'] if state['status'] == 'decided' else None}
    return {
        'schemaVersion': SCHEMA_VERSION,
        'tool': {'name': 'formosa-ux', 'version': report_version()},
        'ruleData': {'version': rule_version, 'sha256': rule_sha},
        'profile': {'id': profile.id if profile else 'formal',
                    'extends': profile.extends if profile else None,
                    'switches': switches},
        'columnKind': 'unicodeCodePoints',
        'input': {
            'files': counts['files'],
            'strings': {'T1': counts['T1'], 'T2': 0, 'T3': counts['T3'], 'direct': counts['direct']},
            'excluded': {'files': counts['excluded_files'], 'strings': counts['excluded_strings']},
        },
        'findings': findings,
        'stats': {
            'findings': len(findings),
            'bySeverity': {s: sum(f['severity'] == s for f in findings)
                           for s in ('error', 'warning', 'info')},
            'byLayer': {layer: sum(f['layer'] == layer for f in findings) for layer in LAYERS},
            'byFixClass': {fix: sum(f['fixClass'] == fix for f in findings) for fix in FIXES},
        },
        'exit': {'code': code, 'status': STATUS[code], 'failOn': fail_on,
                 'errors': clip_errors(errors) if code == 2 else []},
    }


def to_json(report):
    return json.dumps(report, ensure_ascii=False, indent=2) + '\n'


def to_text(report, excerpts, notes):
    """excerpts maps id(finding) to the escaped original span. Every line starts with fixed
    text, so no untrusted value can begin a line (for example a GitHub '::error::' command)."""
    lines = []
    for f in report['findings']:
        where = f['path'] or '（直接輸入）'
        if f['line'] is not None:
            where += ':%d:%d' % (f['line'], f['column'])
        extra = []
        if f['key'] is not None:
            extra.append('key %s' % f['key'])
        if f['tier'] == 'T3':
            extra.append('原始碼字面值，只回報')
        if f['role'] is not None:
            extra.append('角色 %s（%s）' % (f['role'], f['roleSource']))
        excerpt = excerpts.get(id(f))
        fix = ''
        if excerpt is not None:
            fix = '「%s」' % excerpt
            if f['suggestion'] is not None:
                fix += '→「%s」' % quote(f['suggestion'])
        lines.append('%s %s %s %s%s%s' % (
            LABELS[f['severity']], where, f['ruleId'], f['message'],
            (' ' + fix) if fix else '', ('（%s）' % '；'.join(extra)) if extra else ''))
    inp = report['input']
    stats = report['stats']['bySeverity']
    lines.append('摘要：formosa-ux %s（預覽版，%d 條規則），profile %s。' % (
        report['tool']['version'], notes['rules'], report['profile']['id']))
    lines.append('摘要：檢查 %d 個檔案；語系檔字串 %d、JSONL 字串 %d、原始碼字面值 %d（只回報，最高 warning）；'
                 '依排除設定略過 %d 個目錄、%d 個檔案、%d 個字串。' % (
                     inp['files'], inp['strings']['T1'], inp['strings']['direct'],
                     inp['strings']['T3'], notes['excluded_dirs'], inp['excluded']['files'],
                     inp['excluded']['strings']))
    if notes.get('log_strings'):
        lines.append('摘要：略過 console 紀錄訊息（console.log、console.error 等呼叫的引數）中的'
                     '原始碼字面值 %d 個；這些是給工程師看的，不檢查。' % notes['log_strings'])
    lines.append('摘要：發現 %d 筆：錯誤 %d、警告 %d、提示 %d；依忽略設定略過 %d 筆。' % (
        report['stats']['findings'], stats['error'], stats['warning'], stats['info'],
        notes['suppressed']))
    if notes['unchecked']:
        lines.append('摘要：沒有檢查含中文的其他格式檔案 %d 個（%s）；預覽版不讀這些格式。' % (
            sum(n for _, n in notes['unchecked']),
            '、'.join('%s %d' % (ext, n) for ext, n in notes['unchecked'])))
    if notes['disabled']:
        lines.append('摘要：已停用的規則：%s。' % '、'.join(notes['disabled']))
    for err in report['exit']['errors']:
        lines.append('設定或輸入錯誤：%s' % err)
    code = report['exit']['code']
    verdict = {0: '沒有阻擋級發現', 1: '有阻擋級發現', 2: '設定、輸入或規則資料錯誤，這次檢查不算通過'}[code]
    lines.append('結果：%s（--fail-on %s，結束碼 %d）。沒有發現不代表沒有問題：預覽版只檢查字元層、少數詞、3 個 profile 開關，以及少數行銷與道歉用語。' % (
        verdict, report['exit']['failOn'], code))
    return '\n'.join(lines) + '\n'
