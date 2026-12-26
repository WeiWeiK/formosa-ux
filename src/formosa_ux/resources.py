# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Find the shipped rule data, schemas and schema validator.

An installed wheel carries them under formosa_ux/_data/ (pyproject.toml force-include). A source
checkout uses the repository root. Both hold the same files, so the data has one source of truth:
data/, schemas/*.schema.json and tools/validate_schemas.py.
"""

import importlib.util
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
RULES_FILE = os.path.join('data', 'rules', 'first-batch.json')
PROFILES_DIR = os.path.join('data', 'profiles')
VALIDATOR_FILE = os.path.join('tools', 'validate_schemas.py')


class ResourceError(Exception):
    pass


def data_root():
    for root in (os.path.join(_HERE, '_data'), os.path.dirname(os.path.dirname(_HERE))):
        if os.path.isfile(os.path.join(root, RULES_FILE)) and \
                os.path.isfile(os.path.join(root, VALIDATOR_FILE)):
            return root
    raise ResourceError('找不到內附的規則資料（data/rules/first-batch.json）')


_validator_module = None


def validator_module():
    """Load tools/validate_schemas.py as a module (strict JSON and the schema subset)."""
    global _validator_module
    if _validator_module is None:
        path = os.path.join(data_root(), VALIDATOR_FILE)
        spec = importlib.util.spec_from_file_location('formosa_ux._validate_schemas', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _validator_module = module
    return _validator_module


_validators = {}


def schema_validator(name):
    if name not in _validators:
        vs = validator_module()
        path = os.path.join(data_root(), 'schemas', name + '.schema.json')
        _validators[name] = vs.Validator(vs.load_file(path))
    return _validators[name]
