# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Shared helpers. Test inputs are written to temporary folders by the tests themselves."""

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'src')
if SRC not in sys.path:
    sys.path.insert(0, SRC)


def load_validator():
    spec = importlib.util.spec_from_file_location(
        'validate_schemas_for_tests', os.path.join(REPO, 'tools', 'validate_schemas.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VS = load_validator()
REPORT_SCHEMA = VS.Validator(VS.load_file(os.path.join(REPO, 'schemas', 'report.schema.json')))


class Result:
    def __init__(self, proc):
        self.code = proc.returncode
        self.stdout = proc.stdout
        self.text = proc.stdout.decode('utf-8')
        self.stderr = proc.stderr.decode('utf-8', 'replace')

    def json(self):
        return json.loads(self.text)


class CliCase(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='fux-test-')
        self.addCleanup(shutil.rmtree, self.dir)

    def write(self, rel, content, binary=False):
        path = os.path.join(self.dir, *rel.split('/'))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if binary:
            with open(path, 'wb') as fh:
                fh.write(content)
        else:
            with open(path, 'w', encoding='utf-8', newline='') as fh:
                fh.write(content)
        return path

    def cli(self, *args, cwd=None):
        env = dict(os.environ, PYTHONPATH=SRC, PYTHONDONTWRITEBYTECODE='1')
        proc = subprocess.run([sys.executable, '-m', 'formosa_ux'] + list(args),
                              cwd=cwd or self.dir, env=env, capture_output=True, timeout=60)
        return Result(proc)

    def check_json(self, *args, cwd=None):
        res = self.cli('check', '--format', 'json', *args, cwd=cwd)
        report = res.json()
        self.assertValidReport(report)
        self.assertEqual(res.code, report['exit']['code'])
        return res, report

    def assertValidReport(self, report):
        errors = REPORT_SCHEMA.errors(report)
        self.assertEqual(errors, [], 'report does not match report.schema.json')
        stats = report['stats']
        findings = report['findings']
        self.assertEqual(stats['findings'], len(findings))
        for sev, n in stats['bySeverity'].items():
            self.assertEqual(n, sum(f['severity'] == sev for f in findings))

    def ids(self, report):
        return [f['ruleId'] for f in report['findings']]
