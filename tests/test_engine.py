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
        self.assertEqual(total, 297)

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

    def test_u9ebd_mo_words_but_not_the_character_alone(self):
        # 麽 (U+9EBD) is outside Big5 and outside S2', so only these fixed words catch it.
        for text, term, prefer in (('為什麽', '什麽', '什麼'), ('怎麽辦', '怎麽', '怎麼'),
                                   ('那麽多', '那麽', '那麼'), ('這麽大', '這麽', '這麼'),
                                   ('多麽好', '多麽', '多麼')):
            with self.subTest(text=text):
                got = [(text[r.start:r.end], r.suggestion, r.severity)
                       for r in check_text(RULES, FORMAL, text)]
                self.assertEqual(got, [(term, prefer, 'warning')])
        for text in ('幺麽小事', '麽', '什麼', '這麼做之後'):
            with self.subTest(text=text):
                self.assertEqual(run(text), [])


class ToneRules(unittest.TestCase):
    """Tone rules (tone-rules.md): info only, quotes and disclaimers skipped."""

    def spans(self, text, role=None, source=None):
        return [(r.rule.id, text[r.start:r.end]) for r in check_text(
            RULES, FORMAL, text, role, source)]

    def test_tone_rules_are_info_and_never_error(self):
        for rule in RULES.rules:
            if rule.raw['category'] in ('marketing', 'emotion'):
                self.assertEqual(rule.severity, 'info', rule.id)
        for tier in (None, 'T3'):
            self.assertEqual({r.severity for r in check_text(
                RULES, FORMAL, '極致體驗，絕對安全。抱歉，請輸入密碼。', tier=tier)}, {'info'})

    def test_spans_cover_phrase_and_following_pattern(self):
        self.assertEqual(self.spans('很抱歉，您輸入的密碼不正確。'),
                         [('FUX-EMO-002', '抱歉，您輸入的')])
        self.assertEqual(self.spans('極致的體驗，一鍵搞定'),
                         [('FUX-MKT-001', '極致'), ('FUX-MKT-002', '一鍵搞定')])

    def test_quotes_and_titles_are_skipped_but_unclosed_quotes_are_not(self):
        self.assertEqual(self.spans('『極致』與〈完美〉與“震撼”'), [])
        self.assertEqual(self.spans('「極致體驗'), [('FUX-MKT-001', '極致')])

    def test_disclaimer_guard_is_per_clause(self):
        self.assertEqual(self.spans('本公司不保證零風險。'), [])
        self.assertEqual(self.spans('本公司不保證任何結果；投資零風險。'),
                         [('FUX-MKT-002', '零風險')])

    def test_second_marketing_batch(self):
        self.assertEqual(self.spans('賦能企業，一站式解決方案'),
                         [('FUX-MKT-003', '賦能'), ('FUX-MKT-003', '一站式解決方案')])
        self.assertEqual(self.spans('輕鬆駕馭未來'),
                         [('FUX-MKT-001', '駕馭未來'), ('FUX-MKT-002', '輕鬆駕馭')])
        for text in ('請至一站式服務窗口辦理', '天賦能力測驗', '無縫內衣', '掌握未來 7 天的天氣',
                     '請放輕鬆', '請立即更新', '最佳畫質', '「一站式平台」', '本服務不保證無縫整合'):
            with self.subTest(text=text):
                self.assertEqual(self.spans(text), [])
        rule = RULES.by_id['FUX-MKT-003']
        self.assertEqual((rule.layer, rule.severity, rule.raw['category']),
                         ('role', 'info', 'marketing'))
        for role in ('marketing_copy', 'legal_text', 'user_content'):
            with self.subTest(role=role):
                self.assertEqual(self.spans('一站式平台，無縫整合', role, 'declared'), [])

    def test_apology_group_keeps_the_role_rule(self):
        text = '抱歉，此欄位為必填。'
        self.assertEqual([i for i, _ in self.spans(text, 'inline_validation', 'declared')],
                         ['FUX-EMO-001'])
        self.assertEqual([i for i, _ in self.spans(text)], ['FUX-EMO-002'])
        self.assertEqual(self.spans('很抱歉，系統發生錯誤，請稍後再試。', 'error_message',
                                    'declared'), [])


class RegionalTerms(unittest.TestCase):
    """China terms written in Traditional characters (china-terms.md): info, word guards, quotes."""

    def found(self, text, role=None, source=None, tier=None):
        return [(r.rule.id, text[r.start:r.end], r.suggestion, r.severity) for r in check_text(
            RULES, FORMAL, text, role, source, tier) if r.rule.id == 'FUX-LEX-002']

    def test_info_with_suggestion_longest_term_first(self):
        self.assertEqual(self.found('開始視頻通話'),
                         [('FUX-LEX-002', '視頻通話', '視訊通話', 'info')])
        self.assertEqual(self.found('切換全屏幕'), [('FUX-LEX-002', '全屏幕', '全螢幕', 'info')])
        self.assertEqual(self.found('重新啟動服務器', tier='T3'),
                         [('FUX-LEX-002', '服務器', '伺服器', 'info')])
        rule = RULES.by_id['FUX-LEX-002']
        self.assertEqual((rule.layer, rule.severity, rule.fix_class), ('lexical', 'info', 'suggest'))

    def test_word_guards_and_quotes(self):
        for text in ('電視頻道', '全屏東縣', '文字符合', '黑客松', '公民黑客', '頻帶寬度', '「視頻」',
                     '《軟件》'):
            with self.subTest(text=text):
                self.assertEqual(self.found(text), [])
        self.assertEqual([h[1] for h in self.found('「視頻')], ['視頻'])
        self.assertEqual([h[1] for h in self.found('電視上看視頻')], ['視頻'])
        self.assertEqual([h[1] for h in self.found('防範黑客入侵')], ['黑客'])

    def test_zifu_is_not_listed_but_zifuchuan_is(self):
        # 字符 is often glyph, where 字元 would be wrong (oss-fp-measurement.md section 9).
        for text in ('字符邊界', '最多 20 個字符', '文字符號'):
            with self.subTest(text=text):
                self.assertEqual(self.found(text), [])
        self.assertEqual(self.found('輸入字符串'), [('FUX-LEX-002', '字符串', '字串', 'info')])

    def test_marketing_and_legal_roles_skip_tone_rules_only(self):
        text = '業界領先，一鍵搞定的軟件'
        self.assertEqual(sorted({i for i, _ in run(text)}),
                         ['FUX-LEX-002', 'FUX-MKT-001', 'FUX-MKT-002'])
        for role in ('marketing_copy', 'legal_text'):
            with self.subTest(role=role):
                self.assertEqual(run(text, role, 'declared'), [('FUX-LEX-002', 'info')])
                self.assertEqual(run('抱歉，請輸入密碼。', role, 'declared'), [])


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
