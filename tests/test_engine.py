# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Engine tests: the rule data's own examples, role handling, first_check_only, T3 limits."""

import unittest

import helpers  # noqa: F401  (puts src/ on sys.path)
from formosa_ux.engine import LineIndex, check_text
from formosa_ux.ruledata import Profile, RuleSet, load_profile

RULES = RuleSet()
FORMAL = load_profile('formal')


def run(text, role=None, source=None, tier=None, profile=FORMAL):
    return [(r.rule.id, r.severity) for r in check_text(RULES, profile, text, role, source, tier)]


class Examples(unittest.TestCase):
    def test_all_examples_match_expect(self):
        total = 0
        for rule in RULES.rules:
            for n, ex in enumerate(rule.raw['examples']):
                total += 1
                role = ex.get('role')
                source = ex.get('role_source', 'declared') if role is not None else None
                profile = Profile.from_values(ex.get('profile'))
                got = [r for r in check_text(RULES, profile, ex['text'], role, source)
                       if r.rule.id == rule.id]
                with self.subTest(rule=rule.id, example=n):
                    self.assertEqual(bool(got), ex['expect'] == 'flag')
                    if 'severity' in ex:
                        self.assertEqual({r.severity for r in got}, {ex['severity']})
        self.assertEqual(total, 104)

    def test_at_least_five_positive_and_negative_per_rule(self):
        for rule in RULES.rules:
            kinds = [ex['kind'] for ex in rule.raw['examples']]
            self.assertGreaterEqual(kinds.count('positive'), 5, rule.id)
            self.assertGreaterEqual(kinds.count('negative'), 5, rule.id)


class Behaviour(unittest.TestCase):
    def test_formal_pending_switches_do_not_run(self):
        pending = [s for s, st in FORMAL.switches.items() if st['status'] == 'pending']
        self.assertEqual(len(pending), 5)
        self.assertEqual(FORMAL.value('address'), '您')

    def test_role_unknown_skips_role_rules(self):
        self.assertEqual(run('收件地址:'), [('FUX-PROF-004', 'warning')])
        self.assertEqual(run('輸入密碼。'), [])

    def test_declared_role_and_first_check_only(self):
        self.assertEqual(run('收件地址:', 'form_label_help', 'declared'),
                         [('FUX-PROF-003', 'warning')])
        self.assertEqual(run('輸入密碼。', 'inline_validation', 'declared'),
                         [('FUX-PROF-002', 'info')])

    def test_role_from_key_is_below_min_role_source(self):
        self.assertEqual(run('收件地址:', 'form_label_help', 'key'), [('FUX-PROF-004', 'warning')])
        self.assertEqual(run('輸入密碼。', 'inline_validation', 'heuristic'), [])

    def test_non_product_roles_are_never_checked(self):
        self.assertEqual(run('你说的对', 'user_content', 'declared'), [])
        self.assertEqual(run('设定', 'code', 'declared'), [])

    def test_charset_group_is_per_string(self):
        # 设 is in R1, 这 only in S2'; in one string only the R1 finding is kept (ADR 0013).
        self.assertEqual(run('这'), [('FUX-CHAR-002', 'error')])
        self.assertEqual(run('设这'), [('FUX-CHAR-001', 'error')])

    def test_t3_is_never_error_and_never_autofix(self):
        for r in check_text(RULES, FORMAL, '设定:欄', tier='T3'):
            self.assertIn(r.severity, ('warning', 'info'))
            self.assertEqual(r.fix, 'do_not_modify')
            self.assertTrue(r.review)

    def test_fix_classes_follow_owner_decisions(self):
        def fix(text):
            return [(r.fix, r.suggestion) for r in check_text(RULES, FORMAL, text)]
        self.assertEqual(fix('设'), [('safe_autofix', '設')])
        self.assertEqual(fix('汇'), [('suggest', None)])      # two targets
        self.assertEqual(fix('线'), [('suggest', '綫')])      # single target not in Big5
        self.assertEqual(fix('⼈'), [('suggest', None)])      # radical: flag only
        self.assertEqual(fix('\uf91d'), [('safe_autofix', '\u6b04')])  # compatibility ideograph

    def test_lexical_protect_and_overlap(self):
        self.assertEqual(run('皇后來訪'), [])
        self.assertEqual(run('之后來'), [('FUX-LEX-001', 'warning')])


class Positions(unittest.TestCase):
    def test_line_breaks_are_lf_crlf_cr_only(self):
        idx = LineIndex('a\r\nb\rc\nd\u2028e\x0bf\x85g')
        self.assertEqual(idx.position(0), (1, 1))
        self.assertEqual(idx.position(3), (2, 1))
        self.assertEqual(idx.position(5), (3, 1))
        self.assertEqual(idx.position(7), (4, 1))
        self.assertEqual(idx.position(13), (4, 7))


if __name__ == '__main__':
    unittest.main()
