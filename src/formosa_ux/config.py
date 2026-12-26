# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Project settings file (.formosa-ux.json) and path exclusion.

Schema v0 leaves the project settings undefined (schemas-v0.md section 1), so the preview uses
the smallest format that covers what it needs: strict JSON (the same parser as the rule data, no
new dependency), one file at the project root, unknown keys rejected so a typo cannot silently
turn a check off.
"""

import os
import re

from formosa_ux import resources
from formosa_ux.ruledata import SEVERITY_RANK

CONFIG_NAME = '.formosa-ux.json'
KEYS = {'profile', 'fail_on', 'exclude', 'default_excludes', 'disable_rules', 'ignore'}
IGNORE_KEYS = {'path', 'key', 'line', 'rules', 'reason'}
RULE_ID = re.compile(r'FUX-[A-Z]{2,8}-[0-9]{3}\Z')

# ADR 0007 point 4 and AC-15: tests and fixtures are excluded by default; so are dependencies,
# build output and caches. scripts/, tools/, seed and migration paths are not excluded.
DEFAULT_EXCLUDES = (
    'node_modules', 'bower_components', 'vendor', 'dist', 'build', 'out', 'coverage',
    '.git', '.hg', '.svn', '.next', '.nuxt', '.output', '.svelte-kit', '.astro', '.turbo',
    '.cache', '.vercel', '.netlify', 'storybook-static',
    'test', 'tests', '__tests__', '__mocks__', '__fixtures__', 'fixture', 'fixtures', 'e2e',
    'cypress', 'playwright',
    '*.test.*', '*.spec.*', '*.min.js', '*.d.ts',
)


class ConfigError(Exception):
    pass


def compile_glob(pattern):
    """gitignore-like: '*' within a path segment, '**' across segments, '?' one character.
    A pattern without '/' matches a file or directory name at any depth; a leading '/' or an
    inner '/' anchors it to the project root. A matching directory excludes everything in it."""
    anchored = pattern.startswith('/') or '/' in pattern.strip('/')
    body = pattern.strip('/')
    out, i = [], 0
    while i < len(body):
        if body.startswith('**/', i):
            out.append('(?:[^/]+/)*')
            i += 3
        elif body.startswith('**', i):
            out.append('.*')
            i += 2
        elif body[i] == '*':
            out.append('[^/]*')
            i += 1
        elif body[i] == '?':
            out.append('[^/]')
            i += 1
        else:
            out.append(re.escape(body[i]))
            i += 1
    prefix = '' if anchored else '(?:[^/]+/)*'
    return re.compile(prefix + ''.join(out) + r'\Z', re.S)


class Excluder:
    def __init__(self, patterns):
        self.patterns = [compile_glob(p) for p in patterns]

    def matches(self, relpath):
        """True when relpath or one of its parent directories matches."""
        parts = relpath.split('/')
        for n in range(1, len(parts) + 1):
            prefix = '/'.join(parts[:n])
            if any(p.match(prefix) for p in self.patterns):
                return True
        return False


class Config:
    def __init__(self):
        self.path = None
        self.profile = None
        self.fail_on = None
        self.exclude = []
        self.default_excludes = True
        self.disable_rules = []
        self.ignore = []  # dicts: path, key, line, rules


def _need(cond, message):
    if not cond:
        raise ConfigError(message)


def load_config(path):
    cfg = Config()
    if path is None:
        return cfg
    cfg.path = path
    vs = resources.validator_module()
    try:
        data = vs.load_file(path)
    except OSError as exc:
        raise ConfigError('設定檔無法讀取：%s' % (exc.strerror or exc))
    except vs.Invalid as exc:
        raise ConfigError('設定檔不是嚴格的 JSON：%s' % exc)
    _need(isinstance(data, dict), '設定檔要是 JSON 物件')
    unknown = sorted(set(data) - KEYS)
    _need(not unknown, '設定檔有不認得的欄位：%s（可用：%s）' % (
        '、'.join(unknown)[:200], '、'.join(sorted(KEYS))))
    if 'profile' in data:
        _need(isinstance(data['profile'], str) and data['profile'], '設定檔的 profile 要是字串')
        cfg.profile = data['profile']
    if 'fail_on' in data:
        _need(data['fail_on'] in SEVERITY_RANK, '設定檔的 fail_on 要是 error、warning 或 info')
        cfg.fail_on = data['fail_on']
    if 'exclude' in data:
        _need(isinstance(data['exclude'], list) and all(
            isinstance(p, str) and p.strip('/') for p in data['exclude']),
            '設定檔的 exclude 要是路徑樣式的清單')
        cfg.exclude = data['exclude']
    if 'default_excludes' in data:
        _need(isinstance(data['default_excludes'], bool), '設定檔的 default_excludes 要是 true 或 false')
        cfg.default_excludes = data['default_excludes']
    if 'disable_rules' in data:
        _need(isinstance(data['disable_rules'], list) and all(
            isinstance(r, str) and RULE_ID.match(r) for r in data['disable_rules']),
            '設定檔的 disable_rules 要是規則 ID 的清單（例如 FUX-PROF-002）')
        cfg.disable_rules = data['disable_rules']
    if 'ignore' in data:
        _need(isinstance(data['ignore'], list), '設定檔的 ignore 要是清單')
        for n, item in enumerate(data['ignore'], 1):
            where = '設定檔 ignore 第 %d 項' % n
            _need(isinstance(item, dict), where + '要是物件')
            bad = sorted(set(item) - IGNORE_KEYS)
            _need(not bad, where + '有不認得的欄位：%s' % '、'.join(bad)[:200])
            _need(isinstance(item.get('path'), str) and item['path'], where + '要有 path')
            _need('key' in item or 'line' in item, where + '要有 key 或 line')
            _need('key' not in item or isinstance(item['key'], str), where + '的 key 要是字串')
            _need('line' not in item or (isinstance(item['line'], int)
                                         and not isinstance(item['line'], bool)
                                         and item['line'] >= 1), where + '的 line 要是正整數')
            rules = item.get('rules')
            _need(isinstance(rules, list) and rules and all(
                isinstance(r, str) and RULE_ID.match(r) for r in rules),
                where + '要以 rules 列出規則 ID（不接受全部忽略）')
            _need('reason' not in item or isinstance(item['reason'], str), where + '的 reason 要是字串')
            cfg.ignore.append({'path': item['path'].strip('/'), 'key': item.get('key'),
                               'line': item.get('line'), 'rules': set(rules)})
    return cfg


def find_config(root):
    path = os.path.join(root, CONFIG_NAME)
    return path if os.path.isfile(path) else None
