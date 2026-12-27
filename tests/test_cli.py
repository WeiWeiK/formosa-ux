# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""CLI tests: exit codes, report schema, determinism, positions, escaping, exclusions, config."""

import io
import json
import os
import shutil
import socket
import sys
import unittest
from unittest import mock

from helpers import REPO, CliCase

LOCALE = 'src/locales/zh-TW.json'


class ExitCodes(CliCase):
    def test_clean_input_passes(self):
        self.write(LOCALE, '{"a": "您的訂單已送出", "b": "付款方式：信用卡"}')
        res, report = self.check_json('.')
        self.assertEqual(res.code, 0)
        self.assertEqual(report['findings'], [])
        self.assertEqual(report['input']['strings']['T1'], 2)

    def test_tone_findings_do_not_fail_by_default(self):
        self.write(LOCALE, '{"a": "極致體驗，一鍵搞定", "b": "抱歉，請輸入密碼。"}')
        res, report = self.check_json('.')
        self.assertEqual(res.code, 0)
        self.assertEqual(sorted({(f['ruleId'], f['severity']) for f in report['findings']}),
                         [('FUX-EMO-002', 'info'), ('FUX-MKT-001', 'info'),
                          ('FUX-MKT-002', 'info')])
        self.assertEqual(self.check_json('.', '--fail-on', 'warning')[0].code, 0)
        self.assertEqual(self.check_json('.', '--fail-on', 'info')[0].code, 1)

    def test_china_terms_do_not_fail_by_default(self):
        self.write(LOCALE, '{"a": "請重新啟動服務器", "b": "轉到電視頻道"}')
        res, report = self.check_json('.')
        self.assertEqual(res.code, 0)
        self.assertEqual([(f['key'], f['ruleId'], f['severity']) for f in report['findings']],
                         [('a', 'FUX-LEX-002', 'info')])
        self.assertEqual(self.check_json('.', '--fail-on', 'warning')[0].code, 0)
        self.assertEqual(self.check_json('.', '--fail-on', 'info')[0].code, 1)

    def test_error_blocks_and_fail_on(self):
        self.write(LOCALE, '{"a": "设定"}')
        self.assertEqual(self.check_json('.')[0].code, 1)
        self.write(LOCALE, '{"a": "付款方式:信用卡"}')
        self.assertEqual(self.check_json('.')[0].code, 0)
        self.assertEqual(self.check_json('.', '--fail-on', 'warning')[0].code, 1)

    def assertRunError(self, *args):
        res, report = self.check_json(*args)
        self.assertEqual(res.code, 2)
        self.assertEqual(report['exit']['status'], 'run_error')
        self.assertTrue(report['exit']['errors'])
        return report

    def test_bad_inputs_are_never_a_pass(self):
        cases = {
            'broken.json': '{"a": "x",}',
            'dup.json': '{"a": "x", "a": "y"}',
            'lone.json': '{"a": "\\ud800"}',
            'bad.jsonl': '{"text": "好"}\n{"text": 3}\n',
            'extra.jsonl': '{"text": "好", "txt": "x"}\n',
        }
        for name, content in cases.items():
            with self.subTest(name=name):
                self.write(name, content)
                self.assertRunError(name)
        self.write('big5.json', '{"a": "\xa4\xa4"}'.encode('latin-1'), binary=True)
        self.assertRunError('big5.json')
        self.assertRunError('missing.json')
        self.write('README.md', '# 设定')
        self.assertRunError('README.md')

    def test_unsupported_locale_file_in_a_folder_is_an_error(self):
        self.write('config/locales/zh-TW.yml', 'zh-TW:\n  a: 设定\n')
        self.write('src/app.ts', 'const a = "您好";\n')
        report = self.assertRunError('.')
        self.assertIn('YAML', report['exit']['errors'][0])
        self.write('.formosa-ux.json', '{"exclude": ["config/locales/**"]}')
        self.assertEqual(self.check_json('.')[0].code, 0)

    def test_nothing_to_check_is_an_error(self):
        os.makedirs(os.path.join(self.dir, 'empty'))
        self.write('empty/notes.txt', '设定')
        self.assertRunError('empty')

    def test_errors_still_report_other_findings(self):
        self.write('a.json', '{"a": "设定"}')
        self.write('b.json', '{')
        report = self.assertRunError('a.json', 'b.json')
        self.assertEqual(self.ids(report), ['FUX-CHAR-001'])

    def copy_data(self):
        root = os.path.join(self.dir, 'alt')
        shutil.copytree(os.path.join(REPO, 'data'), os.path.join(root, 'data'))
        return os.path.join(root, 'data', 'rules', 'first-batch.json')

    def edit_rules(self, change):
        path = self.copy_data()
        with open(path, encoding='utf-8') as fh:
            data = json.load(fh)
        change(data)
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump(data, fh, ensure_ascii=False)
        return path

    def test_broken_rule_data_is_exit_2(self):
        self.write(LOCALE, '{"a": "您好"}')

        def rule(data, rid):
            return next(r for r in data['rules'] if r['id'] == rid)

        def bad_severity(d):
            rule(d, 'FUX-CHAR-001')['severity'] = 'fatal'

        def unknown_detection(d):
            rule(d, 'FUX-LEX-001')['detection']['type'] = 'residue'

        def duplicate_id(d):
            rule(d, 'FUX-LEX-001')['id'] = 'FUX-CHAR-001'

        def rising_group(d):
            d['first_check_only'][0] = ['FUX-LEX-001', 'FUX-CHAR-001']

        def bad_params(d):
            rule(d, 'FUX-PROF-004')['detection']['params']['target'] = 'colon_anywhere'

        def bad_pattern_params(d):
            rule(d, 'FUX-MKT-001')['detection']['params']['regex'] = '.*'

        def skip_chars_without_follow(d):
            del rule(d, 'FUX-EMO-002')['detection']['params']['followed_by']

        def bad_skip_quoted(d):
            rule(d, 'FUX-LEX-002')['detection']['params']['skip_quoted'] = 'yes'

        for change in (bad_severity, unknown_detection, duplicate_id, rising_group, bad_params,
                       bad_pattern_params, skip_chars_without_follow, bad_skip_quoted):
            with self.subTest(change=change.__name__):
                path = self.edit_rules(change)
                report = self.assertRunError('.', '--rules', path)
                self.assertEqual(report['findings'], [])
                shutil.rmtree(os.path.join(self.dir, 'alt'))
        path = self.copy_data()
        with open(path, 'a', encoding='utf-8') as fh:
            fh.write('{')
        self.assertRunError('.', '--rules', path)
        shutil.rmtree(os.path.join(self.dir, 'alt'))
        path = self.copy_data()
        charset = os.path.join(os.path.dirname(os.path.dirname(path)), 'charsets', 'fmin-r1.json')
        with open(charset, encoding='utf-8') as fh:
            table = json.load(fh)
        table['chars'].pop()
        with open(charset, 'w', encoding='utf-8') as fh:
            json.dump(table, fh, ensure_ascii=False)
        self.assertRunError('.', '--rules', path)

    def test_bad_settings_are_exit_2(self):
        self.write(LOCALE, '{"a": "您好"}')
        self.assertRunError('.', '--profile', 'casual')
        self.write('.formosa-ux.json', '{"exclude": ["x"], "exlcude": ["y"]}')
        self.assertRunError('.')
        self.write('.formosa-ux.json', '{"disable_rules": ["FUX-PROF-999"]}')
        self.assertRunError('.')
        self.write('.formosa-ux.json', '{"ignore": [{"path": "a.json", "key": "a"}]}')
        self.assertRunError('.')
        self.assertEqual(self.cli('check', '.', '--fail-on', 'fatal').code, 2)

    def test_downgrade_when_role_unknown(self):
        def downgrade(d):
            r = next(r for r in d['rules'] if r['id'] == 'FUX-PROF-003')
            r['when_role_unknown'] = 'downgrade'
            d['first_check_only'] = [d['first_check_only'][0]]
        path = self.edit_rules(downgrade)
        self.write('in.jsonl', '{"text": "附件 2:"}\n')
        res, report = self.check_json('in.jsonl', '--rules', path)
        self.assertEqual([(f['ruleId'], f['severity'], f['role']) for f in report['findings']],
                         [('FUX-PROF-003', 'info', None)])


class Report(CliCase):
    def sample(self):
        self.write(LOCALE, '{"a": "设定", "b": {"c": "付款方式:信用卡"}, "d": "你好"}')
        self.write('src/App.tsx', 'export const A = () => <p title="訂單:一">无法连线</p>;\n')
        self.write('strings.jsonl', '{"id": "x", "text": "收件地址:", "role": "form_label_help"}\n')

    def test_deterministic_bytes(self):
        self.sample()
        for fmt in ('json', 'text'):
            first = self.cli('check', '.', '--format', fmt).stdout
            second = self.cli('check', '.', '--format', fmt).stdout
            self.assertEqual(first, second)
        other = self.cli('check', os.path.join(self.dir, 'src'), os.path.join(self.dir, 'strings.jsonl'),
                         '--root', self.dir, '--format', 'json', cwd=REPO)
        self.assertEqual(other.json()['findings'], self.cli('check', '.', '--format', 'json').json()['findings'])
        out = os.path.join(self.dir, 'r.json')
        res = self.cli('check', '.', '--output', out)
        with open(out, 'rb') as fh:
            self.assertEqual(fh.read(), self.cli('check', '.', '--format', 'json').stdout)
        self.assertEqual(res.code, 1)

    def test_report_fields(self):
        self.sample()
        res, report = self.check_json('.')
        self.assertEqual(report['profile']['id'], 'formal')
        self.assertEqual(report['input']['files'], 3)
        by_tier = {}
        for f in report['findings']:
            by_tier.setdefault(f['tier'], []).append(f['ruleId'])
            self.assertNotIn('设', json.dumps(f, ensure_ascii=False).replace('"suggestion"', ''))
        self.assertIn('T3', by_tier)
        self.assertIn(None, by_tier)
        for f in report['findings']:
            if f['tier'] == 'T3':
                self.assertIn(f['severity'], ('warning', 'info'))
                self.assertEqual(f['fixClass'], 'do_not_modify')

    def test_no_network(self):
        # AC-02: the check never opens a socket. The container run (--network none) is in CI.
        self.sample()
        from formosa_ux import cli

        def refuse(*a, **k):
            raise AssertionError('network access attempted')
        buf = io.BytesIO()
        fake = io.TextIOWrapper(buf, encoding='utf-8')
        cwd = os.getcwd()
        try:
            os.chdir(self.dir)
            with mock.patch.object(socket.socket, 'connect', refuse), \
                    mock.patch.object(socket, 'create_connection', refuse), \
                    mock.patch.object(socket, 'getaddrinfo', refuse), \
                    mock.patch.object(sys, 'stdout', fake):
                code = cli.main(['check', '.', '--format', 'json'])
                fake.flush()
        finally:
            os.chdir(cwd)
        self.assertEqual(code, 1)
        self.assertTrue(json.loads(buf.getvalue().decode('utf-8'))['findings'])

    def test_self_test_command(self):
        res = self.cli('self-test')
        self.assertEqual(res.code, 0, res.text)
        self.assertIn('297 個範例：297 個符合、0 個不符', res.text)


class Positions(CliCase):
    def one(self, content, name='zh-TW.json'):
        self.write(name, content)
        res, report = self.check_json(name)
        self.assertEqual(len(report['findings']), 1, report['findings'])
        f = report['findings'][0]
        return f['line'], f['column'], f['endLine'], f['endColumn']

    def test_outside_bmp(self):
        # schemas-v0.md 7.2: the colon after 𠮷田的帳號 is column 13 to 14.
        self.assertEqual(self.one('{"k": "\U00020bb7田的帳號:"}'), (1, 13, 1, 14))
        self.assertEqual(self.one('{"k": "\\ud842\\udfb7田的帳號:"}'), (1, 24, 1, 25))
        self.assertEqual(self.one('const a = "\U00020bb7设";\n', 'a.ts'), (1, 13, 1, 14))

    def test_escape_sequence_covers_the_whole_escape(self):
        self.assertEqual(self.one('{"k": "\\u8fd9個"}'), (1, 8, 1, 14))

    def test_line_breaks_bom_and_u2028(self):
        self.assertEqual(self.one('{\r\n"a": "x",\r\n"b": "设"}'), (3, 7, 3, 8))
        self.assertEqual(self.one('{\r"a": "x",\r"b": "设"}'), (3, 7, 3, 8))
        self.assertEqual(self.one('\ufeff{"k": "设"}'), (1, 8, 1, 9))
        self.assertEqual(self.one('{"k": "a\u2028设"}'), (1, 10, 1, 11))
        self.assertEqual(self.one('{"k": "a\\n设"}'), (1, 11, 1, 12))


class Escaping(CliCase):
    def test_control_characters_and_workflow_commands(self):
        self.write('zh-TW.json', '{"a\\n::error::pwned\\u202e": "设定"}')
        res, report = self.check_json('zh-TW.json')
        key = report['findings'][0]['key']
        self.assertEqual(key, 'a\\u000a::error::pwned\\u202e')
        text = self.cli('check', 'zh-TW.json')
        for line in text.text.splitlines():
            self.assertFalse(line.lstrip().startswith('::'), line)
        self.assertIn('\\u000a::error::pwned', text.text)
        self.assertNotIn('\u202e', text.text)

    def test_path_with_newline(self):
        name = 'x\n::warning::y.json'
        self.write(name, '{"a": "设定"}')
        res, report = self.check_json(name)
        self.assertEqual(report['findings'][0]['path'], 'x\\u000a::warning::y.json')
        for line in self.cli('check', name).text.splitlines():
            self.assertFalse(line.lstrip().startswith('::'), line)

    def test_long_key_is_cut(self):
        self.write('zh-TW.json', '{"%s": "设定"}' % ('k' * 400))
        key = self.check_json('zh-TW.json')[1]['findings'][0]['key']
        self.assertEqual(len(key), 256)
        self.assertTrue(key.endswith('…'))


class SourceFiles(CliCase):
    def test_comments_are_skipped(self):
        self.write('src/a.ts', '// 设定\n/* 设定 */\nconst a = 1; // 你好\n')
        self.write('src/b.vue', '<template>\n  <!-- 设定 -->\n  <p>您好</p>\n</template>\n'
                                '<script>\n// 设定\nconst t = "您好";\n</script>\n'
                                '<style>.a{content:"设"}</style>\n')
        res, report = self.check_json('src')
        self.assertEqual(report['findings'], [])
        self.assertEqual(report['input']['strings']['T3'], 2)

    def test_literals_template_and_jsx_text(self):
        self.write('a.tsx', 'const r = /"设"/g;\n'
                            'const t = `共 ${n} 筆，状態:${s}`;\n'
                            'const v = <p>你的訂單 {x} 设定</p>;\n'
                            "const w = x ? '设定' : \"頁面\";\n")
        res, report = self.check_json('a.tsx')
        got = [(f['line'], f['column'], f['ruleId']) for f in report['findings']]
        self.assertEqual(got, [(2, 21, 'FUX-CHAR-001'), (2, 23, 'FUX-PROF-004'),
                               (3, 14, 'FUX-PROF-001'), (3, 23, 'FUX-CHAR-001'),
                               (4, 16, 'FUX-CHAR-001')])
        self.assertEqual(res.code, 0)  # T3 is at most warning

    def test_console_arguments_are_counted_not_checked(self):
        self.write('a.ts', 'console.log("登入失败", e); const a = "设定"; toast("连线中");\n'
                           'console.error(`使用者 ${u.name("设")} 的设定 (x)`,\n'
                           '  f("內部(设)"), { a: [1, (2)] }, \'纪錄)\')\n'
                           'throw new Error("无法連線");\n'
                           "alert('设定'); window.console.warn('设'); myconsole.log('设');\n"
                           'console.debug(/\\)/, "设") ; const b = "设";\n'
                           'console . info ?.("设"); console.table(["设"]);\n')
        res, report = self.check_json('a.ts')
        got = [(f['line'], f['column']) for f in report['findings']]
        self.assertEqual(got, [(1, 36), (1, 48), (1, 49), (4, 18), (5, 8), (5, 55), (6, 39)])
        self.assertEqual(report['input']['strings']['T3'], 6)
        text = self.cli('check', 'a.ts').text
        self.assertIn('略過 console 紀錄訊息（console.log、console.error 等呼叫的引數）中的'
                      '原始碼字面值 9 個', text)

    def test_unclosed_console_call_does_not_hide_the_rest(self):
        self.write('a.ts', 'console.log("设定"\nconst b = "设";\n')
        res, report = self.check_json('a.ts')
        self.assertEqual([f['line'] for f in report['findings']], [1, 2])
        self.assertNotIn('略過 console', self.cli('check', 'a.ts').text)

    def test_console_arguments_in_vue_template(self):
        self.write('a.vue', '<template><button @click="console.log(\'设定\')">设定</button>'
                            '</template>\n<script>\nconsole.log(\n  "设",\n  `${"设"}`\n);\n'
                            'const t = "设";\n</script>\n')
        res, report = self.check_json('a.vue')
        self.assertEqual([f['line'] for f in report['findings']], [1, 7])
        self.assertIn('原始碼字面值 3 個', self.cli('check', 'a.vue').text)

    def test_han_identifiers_are_not_text(self):
        self.write('a.ts', "const m = {請款單:'1', 出貨單: '2'}[k];\nsay(`x`, { 秒: s });\n"
                           "const 中文 = obj.名稱;\nconst v = <p>狀態:{x}</p>;\n")
        res, report = self.check_json('a.ts')
        self.assertEqual([(f['line'], f['ruleId']) for f in report['findings']],
                         [(4, 'FUX-PROF-004')])

    def test_other_formats_are_named_in_the_summary(self):
        self.write('src/a.ts', 'const a = "您好";\n')
        self.write('docs/guide.md', '# 设定\n')
        res = self.cli('check', '.')
        self.assertEqual(res.code, 0)
        self.assertIn('沒有檢查含中文的其他格式檔案 1 個（.md 1）', res.text)

    def test_default_and_configured_excludes(self):
        bad = 'const a = "设定";\n'
        for rel in ('src/app.ts', 'tests/a.ts', 'src/__tests__/b.ts', 'src/a.test.ts',
                    'src/b.spec.tsx', 'node_modules/pkg/index.js', 'dist/app.js',
                    'src/fixtures/c.ts', 'src/legacy/old.ts', 'scripts/seed.ts'):
            self.write(rel, bad)
        res, report = self.check_json('.')
        self.assertEqual(sorted({f['path'] for f in report['findings']}),
                         ['scripts/seed.ts', 'src/app.ts', 'src/legacy/old.ts'])
        self.assertEqual(report['input']['excluded']['files'], 2)
        res, report = self.check_json('.', '--exclude', 'src/legacy/**', '--exclude', 'scripts')
        self.assertEqual({f['path'] for f in report['findings']}, {'src/app.ts'})
        res, report = self.check_json('.', '--no-default-excludes')
        self.assertEqual(len({f['path'] for f in report['findings']}), 10)
        res, report = self.check_json('tests/a.ts')  # an explicit file is always checked
        self.assertEqual(len(report['findings']), 1)
        res, report = self.check_json('tests')  # so is an explicit folder
        self.assertEqual(len(report['findings']), 1)

    def test_inline_ignore(self):
        self.write('a.ts', 'const a = "设定"; // formosa-ux-ignore-line FUX-CHAR-001 -- 舊資料\n'
                           '// formosa-ux-ignore-next-line FUX-PROF-004\n'
                           'const b = "狀態:设";\n')
        res, report = self.check_json('a.ts')
        self.assertEqual(self.ids(report), ['FUX-CHAR-001'])
        self.assertEqual(report['findings'][0]['line'], 3)
        self.assertIn('依忽略設定略過 2 筆', self.cli('check', 'a.ts').text)
        self.write('b.ts', 'const a = "设定"; // formosa-ux-ignore-line\n')
        self.assertEqual(self.check_json('b.ts')[0].code, 2)


class Settings(CliCase):
    def test_project_profile_disable_and_ignore(self):
        self.write(LOCALE, '{"a": "您的訂單", "b": "你的訂單", "c": "设定"}')
        self.write('profile.json', json.dumps({
            'schema_version': '0.2.0', 'id': 'my-app', 'name': '我的產品',
            'description': '測試用', 'extends': 'formal',
            'switches': {'address': {'status': 'decided', 'value': '你',
                                     'decided_on': '2026-12-26', 'basis': '測試'}}},
            ensure_ascii=False))
        self.write('.formosa-ux.json', json.dumps({
            'profile': 'profile.json',
            'ignore': [{'path': LOCALE, 'key': 'c', 'rules': ['FUX-CHAR-001'], 'reason': '測試'}]}))
        res, report = self.check_json('.')
        self.assertEqual(report['profile']['id'], 'my-app')
        self.assertEqual(report['profile']['extends'], 'formal')
        self.assertEqual([(f['ruleId'], f['key']) for f in report['findings']],
                         [('FUX-PROF-001', 'a')])
        self.assertEqual(res.code, 0)
        res, report = self.check_json('.', '--disable-rule', 'FUX-PROF-001')
        self.assertEqual(report['findings'], [])
        res, report = self.check_json('.', '--profile', 'formal')
        self.assertEqual([f['key'] for f in report['findings']], ['b'])

    def test_jsonl_roles(self):
        self.write('in.jsonl', '\n'.join([
            '{"id": "1", "text": "收件地址:", "role": "form_label_help"}',
            '{"id": "2", "text": "收件地址:"}',
            '{"id": "3", "text": "收件地址:", "role": "form_label_help", "role_source": "key"}',
            '{"id": "4", "text": "你说的对", "role": "user_content"}',
        ]) + '\n')
        res, report = self.check_json('in.jsonl')
        self.assertEqual([(f['key'], f['ruleId'], f['role'], f['roleSource'], f['tier'])
                          for f in report['findings']],
                         [('1', 'FUX-PROF-003', 'form_label_help', 'declared', None),
                          ('2', 'FUX-PROF-004', None, None, None),
                          ('3', 'FUX-PROF-004', None, None, None)])
        self.assertEqual(report['input']['strings']['direct'], 4)
        self.assertEqual(report['input']['excluded']['strings'], 1)


if __name__ == '__main__':
    unittest.main()
