#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
r"""Build the character-layer tables for FUX-CHAR-001, FUX-CHAR-002 and FUX-CHAR-003 from Unihan.

    python3 -I tools/build_charsets.py --unihan PATH/Unihan.zip           # write data/charsets/
    python3 -I tools/build_charsets.py --unihan PATH/Unihan.zip --check   # compare, write nothing
    python3 -I tools/build_charsets.py --unihan PATH/Unihan.zip --repo PATH
    python3 -I tools/build_charsets.py --examples   # rule examples vs committed tables; no Unihan

Unihan.zip is not in the repository. Download the pinned release from UNIHAN_URL below; the
script refuses any file whose SHA-256 differs from UNIHAN_SHA256. Output is a pure function of
that file: sorted code points, fixed key order, UTF-8, LF, one trailing newline. Standard library
only; no network access.

Definitions (docs/planning/charsets-unihan.md; ADR 0005; E2 and G5 in docs/research/experiments):

- fmin-r1: has kGB0, has no kBigFive, has kTraditionalVariant and none of its values is the
  character itself.
- fmin-s2-prime: has kGB0, has no kBigFive, and the character itself is among its
  kTraditionalVariant values (S2, 284), minus the 3 characters excluded at the G5 freeze.
- fmin-r3: the compatibility ideographs that have kCompatibilityVariant (their canonical
  decomposition), plus the Kangxi Radicals and CJK Radicals Supplement blocks as ranges.

Exit status: 0 when written or identical, 1 when --check finds a difference, 2 for a usage or
input error.
"""

import argparse
import hashlib
import json
import os
import sys
import zipfile

UNIHAN_VERSION = '18.0.0'
UNIHAN_URL = 'https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip'
UNIHAN_SHA256 = '4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e'
FIELDS = ('kGB0', 'kBigFive', 'kTraditionalVariant', 'kCompatibilityVariant')
OUT_DIR = os.path.join('data', 'charsets')
LICENSE = 'Unicode-3.0'
SOURCE_ID = 'unihan'
GENERATOR = 'tools/build_charsets.py'

# Excluded from S2 at the G5 freeze, before any corpus was read (ADR 0005; G5 section 7).
S2_EXCLUSIONS = (
    (0x5742, '(a)', '日本人名、地名照用的標準字形。'),
    (0x7962, '(b)', '臺灣基督教文字用作對上帝的代名詞。'),
    (0x54A4, '(c)', '有能具體說明的合法用途（固定詞語）。'),
)
COMPAT_RANGES = ((0xF900, 0xFAFF), (0x2F800, 0x2FA1F))
RADICAL_RANGES = (
    (0x2F00, 0x2FDF, 'Kangxi Radicals'),
    (0x2E80, 0x2EFF, 'CJK Radicals Supplement'),
)


def u(cp):
    return 'U+%04X' % cp


def parse_cp(token):
    # Unihan variant values look like U+XXXX, some with a <source suffix.
    token = token.split('<', 1)[0]
    if not token.startswith('U+'):
        raise ValueError('bad code point %r' % token)
    return int(token[2:], 16)


def load(path):
    with open(path, 'rb') as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if digest != UNIHAN_SHA256:
        raise SystemExit('error: %s has SHA-256 %s, expected %s (Unihan %s)'
                         % (path, digest, UNIHAN_SHA256, UNIHAN_VERSION))
    data = {}
    with zipfile.ZipFile(path) as zf:
        for name in sorted(zf.namelist()):
            for line in zf.read(name).decode('utf-8').splitlines():
                if not line.startswith('U+'):
                    continue
                cp, field, value = line.split('\t', 2)
                fields = data.setdefault(parse_cp(cp), {})
                if field in FIELDS:
                    fields[field] = value
    return data


def chars_sha256(cps):
    return hashlib.sha256(''.join(chr(c) for c in cps).encode('utf-8')).hexdigest()


def source_block(fields):
    return {
        'id': SOURCE_ID,
        'name': 'Unicode Han Database (Unihan)',
        'version': UNIHAN_VERSION,
        'url': UNIHAN_URL,
        'sha256': UNIHAN_SHA256,
        'fields': list(fields),
    }


def entry(cp, targets, data=None):
    item = {'cp': u(cp), 'char': chr(cp), 'targets': [chr(t) for t in targets]}
    if data is not None:
        item['targets_in_big5'] = [bool(data.get(t, {}).get('kBigFive')) for t in targets]
    return item


def build(data):
    gb_not_big5 = sorted(cp for cp, d in data.items() if 'kGB0' in d and 'kBigFive' not in d)
    trad = {cp: [parse_cp(t) for t in d['kTraditionalVariant'].split()]
            for cp, d in data.items() if 'kTraditionalVariant' in d}

    r1 = [cp for cp in gb_not_big5 if cp in trad and cp not in trad[cp]]
    s2 = [cp for cp in gb_not_big5 if cp in trad and cp in trad[cp]]
    no_trad = [cp for cp in gb_not_big5 if cp not in trad]
    shared_big5 = sorted(cp for cp in trad if cp not in trad[cp] and 'kBigFive' in data[cp])
    not_gb0 = sorted(cp for cp in trad if cp not in trad[cp]
                     and 'kBigFive' not in data[cp] and 'kGB0' not in data[cp])
    excluded = {cp for cp, _, _ in S2_EXCLUSIONS}
    if not excluded <= set(s2):
        raise SystemExit('error: an S2 exclusion is not in S2')
    s2p = [cp for cp in s2 if cp not in excluded]

    def targets(cp):
        return sorted(t for t in trad.get(cp, []) if t != cp)

    def in_big5(cp):
        return 'kBigFive' in data.get(cp, {})

    r1_multi = sum(1 for cp in r1 if len(targets(cp)) > 1)
    r1_one_not_big5 = sum(1 for cp in r1 if len(targets(cp)) == 1 and not in_big5(targets(cp)[0]))
    r1_multi_one_big5 = sum(1 for cp in r1 if len(targets(cp)) > 1
                            and sum(map(in_big5, targets(cp))) == 1)
    r1_table = {
        'charset': 'fmin-r1',
        'rules': ['FUX-CHAR-001'],
        'description': 'F-min R1：簡體專用字。kGB0 有值、kBigFive 沒有值、kTraditionalVariant 有值且不含自身。',
        'license': LICENSE,
        'source': source_block(('kGB0', 'kBigFive', 'kTraditionalVariant')),
        'generator': GENERATOR,
        'count': len(r1),
        'chars_sha256': chars_sha256(r1),
        'targets_note': 'targets 是 kTraditionalVariant 中自身以外的值，依碼位排序；targets_in_big5 標出各值是否有 kBigFive。Unihan 的值不一定是臺灣通行字形，哪些可以機械替換尚未決定（ADR 0008；docs/planning/charsets-unihan.md）。',
        'targets_summary': {
            'one': len(r1) - r1_multi,
            'one_not_in_big5': r1_one_not_big5,
            'two_or_more': r1_multi,
            'two_or_more_with_exactly_one_in_big5': r1_multi_one_big5,
        },
        'exclusions': [],
        'not_included': [
            {'category': 'shared-form-in-big5',
             'count': len(shared_big5),
             'reason': 'kTraditionalVariant 不含自身，但 kBigFive 有值：Big5 收錄的字形（例如「异」「洁」）。依定義不收；臺灣文字中是否常用，沒有逐字審查。「干」「里」「后」的 kTraditionalVariant 含自身，不在此類。'},
            {'category': 'not-in-gb2312',
             'count': len(not_gb0),
             'reason': 'kTraditionalVariant 不含自身、kBigFive 沒有值，但 kGB0 也沒有值：GB2312 以外的簡化字。依 E2 的定義不收。'},
            {'category': 'self-in-traditional-variant',
             'count': len(s2),
             'reason': 'kGB0 有值、kBigFive 沒有值，kTraditionalVariant 含自身。不屬於 R1，另由 fmin-s2-prime 處理。'},
        ],
        'chars': [entry(cp, targets(cp), data) for cp in r1],
    }

    s2_table = {
        'charset': 'fmin-s2-prime',
        'rules': ['FUX-CHAR-002'],
        'description': 'S2′：kGB0 有值、kBigFive 沒有值、kTraditionalVariant 含自身的字（S2），扣除 G5 凍結時排除的 3 字。',
        'license': LICENSE,
        'source': source_block(('kGB0', 'kBigFive', 'kTraditionalVariant')),
        'generator': GENERATOR,
        'count': len(s2p),
        'chars_sha256': chars_sha256(s2p),
        's2_count': len(s2),
        's2_chars_sha256': chars_sha256(s2),
        'targets_note': 'targets 是 kTraditionalVariant 中自身以外的值，只供建議（FUX-CHAR-002 的 fix_class 是 suggest）。',
        'exclusions': [
            {'cp': u(cp), 'char': chr(cp), 'criterion': crit, 'reason': reason,
             'basis': 'ADR 0005；G5 第 7 節（凍結時決定，沒有看過語料）'}
            for cp, crit, reason in S2_EXCLUSIONS
        ],
        'not_included': [
            {'category': 'no-traditional-variant',
             'count': len(no_trad),
             'reason': 'kGB0 有值、kBigFive 沒有值，但沒有 kTraditionalVariant。不在 S2 的定義內，沒有逐字審查。'},
        ],
        'chars': [entry(cp, targets(cp), data) for cp in s2p],
    }

    compat = sorted(cp for cp, d in data.items()
                    if any(lo <= cp <= hi for lo, hi in COMPAT_RANGES))
    with_var = [cp for cp in compat if 'kCompatibilityVariant' in data[cp]]
    unified = [cp for cp in compat if 'kCompatibilityVariant' not in data[cp]]
    r3_table = {
        'charset': 'fmin-r3',
        'rules': ['FUX-CHAR-003'],
        'description': 'F-min R3：有標準分解的相容表意字（列在 chars），以及康熙部首與部首補充兩個區塊（列在 ranges）。',
        'license': LICENSE,
        'source': source_block(('kCompatibilityVariant',)),
        'generator': GENERATOR,
        'count': len(with_var),
        'chars_sha256': chars_sha256(with_var),
        'targets_note': 'targets 是 kCompatibilityVariant 的值，也就是標準分解，只有一個，可以機械替換（ADR 0008）。',
        'ranges': [
            {'first': u(lo), 'last': u(hi), 'block': name, 'targets': None,
             'note': '依 ADR 0005 以區塊範圍偵測。部首對應的統一表意字（EquivalentUnifiedIdeograph.txt）還不在 sources.json，所以不提供替換字，見 docs/planning/charsets-unihan.md。'}
            for lo, hi, name in RADICAL_RANGES
        ],
        'exclusions': [
            {'cp': u(cp), 'char': chr(cp),
             'reason': '在相容表意字區塊內，但它是統一表意字，沒有 kCompatibilityVariant（沒有標準分解）。',
             'basis': 'ADR 0005；FUX-CHAR-003 的例外'}
            for cp in unified
        ],
        'not_included': [],
        'chars': [entry(cp, [parse_cp(data[cp]['kCompatibilityVariant'])]) for cp in with_var],
    }
    return [r1_table, s2_table, r3_table]


def render(table):
    return json.dumps(table, ensure_ascii=False, indent=1) + '\n'


RULE_CHARSETS = {'FUX-CHAR-001': 'fmin-r1', 'FUX-CHAR-002': 'fmin-s2-prime', 'FUX-CHAR-003': 'fmin-r3'}


def check_examples(repo):
    # Each example of the three rules, checked on its own (no first_check_only), against the
    # committed tables: expect "flag" needs a hit, expect "pass" needs none.
    hits = {}
    for rule, name in RULE_CHARSETS.items():
        with open(os.path.join(repo, OUT_DIR, name + '.json'), encoding='utf-8') as fh:
            table = json.load(fh)
        chars = {item['char'] for item in table['chars']}
        ranges = [(int(r['first'][2:], 16), int(r['last'][2:], 16)) for r in table.get('ranges', [])]
        hits[rule] = (chars, ranges)
    with open(os.path.join(repo, 'data', 'rules', 'first-batch.json'), encoding='utf-8') as fh:
        rules = json.load(fh)['rules']
    total = failed = 0
    for rule in rules:
        if rule['id'] not in hits:
            continue
        chars, ranges = hits[rule['id']]
        for i, ex in enumerate(rule['examples']):
            hit = any(c in chars or any(lo <= ord(c) <= hi for lo, hi in ranges) for c in ex['text'])
            ok = ('flag' if hit else 'pass') == ex['expect']
            total += 1
            failed += not ok
            if not ok:
                print('FAIL %s examples[%d] expect %s: %s' % (rule['id'], i, ex['expect'], ex['text']))
    print('%d examples checked, %d failed' % (total, failed))
    return 1 if failed else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Build data/charsets/ from a pinned Unihan.zip.')
    ap.add_argument('--unihan', help='path to Unihan.zip (%s)' % UNIHAN_VERSION)
    ap.add_argument('--repo', default='.', help='repository root (default: current directory)')
    ap.add_argument('--check', action='store_true', help='compare with the committed files only')
    ap.add_argument('--examples', action='store_true',
                    help='check the examples of FUX-CHAR-001..003 against the committed tables')
    args = ap.parse_args(argv)
    if args.examples:
        return check_examples(args.repo)
    if not args.unihan:
        ap.error('--unihan is required unless --examples is given')
    tables = build(load(args.unihan))
    out_dir = os.path.join(args.repo, OUT_DIR)
    status = 0
    for table in tables:
        path = os.path.join(out_dir, table['charset'] + '.json')
        text = render(table).encode('utf-8')
        if args.check:
            try:
                with open(path, 'rb') as fh:
                    same = fh.read() == text
            except FileNotFoundError:
                same = False
            print('%s %s %d' % ('same' if same else 'DIFF', path, table['count']))
            status = status or (0 if same else 1)
        else:
            os.makedirs(out_dir, exist_ok=True)
            with open(path, 'wb') as fh:
                fh.write(text)
            print('wrote %s %d' % (path, table['count']))
    return status


if __name__ == '__main__':
    sys.exit(main())
