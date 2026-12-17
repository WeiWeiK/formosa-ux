#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
r"""Check the Formosa UX JSON Schemas, their examples and the shipped profiles.

    python3 -I tools/validate_schemas.py               # run from the repository root
    python3 -I tools/validate_schemas.py --self-test   # the validator's own tests
    python3 -I tools/validate_schemas.py --schema report a.json [b.json ...]
    python3 -I tools/validate_schemas.py --repo PATH   # a checkout somewhere else

The default run checks that every schemas/NAME.schema.json is strict JSON inside the subset
below; that schemas/examples/NAME/valid/*.json pass schema NAME; that
schemas/examples/NAME/invalid/*.json fail it with exactly the one (keyword, instancePath) pair
listed in schemas/examples/NAME/expected-failures.json, which looks like
{"cases": {"FILE.json": {"reason": "...", "keyword": "...", "instancePath": "/a/0"}}};
that every schema has valid and invalid examples and nothing else lies under schemas/; and
that data/profiles/*.json pass the profile schema, with id equal to the file name and extends
naming another shipped profile that is itself a base profile (one level only).

Output: one line per file, then a summary on stderr. Exit status 0 when every file is as
expected, 1 when a file is not, 2 for a usage error. Standard library only; the script reads
files and never imports or runs anything from the repository.

Strict JSON: UTF-8 without a byte order mark; no duplicate keys, NaN, Infinity, numbers too
large for a double, integers outside +-(2**53 - 1) (the range a double holds exactly), nesting
deeper than 200 levels or unpaired surrogate escapes.

Schema subset (draft 2020-12). Any other keyword is an error, so no keyword is silently
ignored. Root only: $schema (the 2020-12 URI), $defs. Annotations: $comment, title,
description. Applicators: $ref ("#/$defs/NAME" only), allOf, if, then, else, not,
properties, additionalProperties, propertyNames, items (one schema for all items), contains.
Assertions: type, enum, const, required, minProperties, maxProperties, minItems, maxItems,
uniqueItems, minLength, maxLength, pattern, minimum, maximum. Rejected, among others: $id,
oneOf, anyOf, format, default, examples, patternProperties, prefixItems. Booleans are not
numbers; 1 equals 1.0; string lengths count code points.

Patterns: a subset that means the same in Python re and ECMA-262. Printable ASCII only; write
other characters as \uXXXX (no surrogates). A pattern starts with ^ and ends with $, and the
final $ matches only at the very end (Python's own $ also matches before a final line feed).
Allowed: literals; \X for X in ^$\.*+?()[]{}|/ (and \- in a class); classes [...] and [^...]
with ranges, - only first, last or in a range; groups (...) and (?:...); | only inside a
group; the greedy quantifiers * + ? {n} {n,} {n,m}. Not allowed: ., \d, \w, \s, \b,
lookaround, backreferences, named groups, flags, lazy quantifiers, && || -- ~~ in a class.

Errors are (keyword, instancePath) pairs. then, else, allOf and $ref report the keyword that
failed inside them; a false subschema reports the keyword that applied it (properties,
additionalProperties, items, ...); required and propertyNames report the property's own path.
"""
import argparse
import json
import math
import os
import re
import sys
import warnings

DIALECT = 'https://json-schema.org/draft/2020-12/schema'
ANNOTATIONS = {'$comment', 'title', 'description'}
SUBSCHEMA = {'not', 'if', 'then', 'else', 'additionalProperties', 'propertyNames', 'items',
             'contains'}
COUNTS = {'minProperties', 'maxProperties', 'minItems', 'maxItems', 'minLength', 'maxLength'}
KEYWORDS = ANNOTATIONS | SUBSCHEMA | COUNTS | {
    '$ref', 'allOf', 'properties', 'type', 'enum', 'const', 'required', 'uniqueItems',
    'pattern', 'minimum', 'maximum'}
TYPES = {'null', 'boolean', 'object', 'array', 'number', 'string', 'integer'}
REF = re.compile(r'#/\$defs/([A-Za-z][A-Za-z0-9_]*)\Z')
DEF_NAME = re.compile(r'[A-Za-z][A-Za-z0-9_]*\Z')
FILE_NAME = re.compile(r'[a-z0-9][a-z0-9-]*\.json\Z')
SCHEMA_FILE = re.compile(r'([a-z0-9][a-z0-9-]*)\.schema\.json\Z')
UNSAFE = re.compile('[\\x00-\\x1f\\x7f-\\x9f\\u2028\\u2029\\u202a-\\u202e\\u2066-\\u2069]')
SURROGATE = re.compile('[\ud800-\udfff]')
SYNTAX = frozenset('^$\\.*+?()[]{}|')
ESCAPABLE = SYNTAX | {'/'}
HEX = frozenset('0123456789abcdefABCDEF')
QUANTIFIER = re.compile(r'[*+?]|\{([0-9]+)(,([0-9]*))?\}')
MAX_BYTES = 4 * 1024 * 1024
MAX_DEPTH = 200
MAX_EXACT_INTEGER = 2 ** 53 - 1

MANIFEST_SCHEMA = {
    '$schema': DIALECT, 'type': 'object', 'additionalProperties': False, 'required': ['cases'],
    'properties': {'cases': {
        'type': 'object', 'propertyNames': {'pattern': '^[a-z0-9][a-z0-9-]*\\.json$'},
        'additionalProperties': {
            'type': 'object', 'additionalProperties': False,
            'required': ['reason', 'keyword', 'instancePath'],
            'properties': {
                'reason': {'type': 'string', 'minLength': 1},
                'keyword': {'enum': sorted(KEYWORDS - ANNOTATIONS - {'if'})},
                'instancePath': {'type': 'string', 'pattern': '^(?:/[^/]*)*$'}}}}}}


class Invalid(ValueError):
    """A file that is not strict JSON, or a schema outside the subset."""


class UsageError(Exception):
    """Bad command line; exit status 2."""


# ----------------------------------------------------------------------------- strict JSON

def _no_duplicates(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise Invalid('duplicate key %s' % json.dumps(key))
        obj[key] = value
    return obj


def _no_constant(name):
    raise Invalid('%s is not JSON' % name)


def _finite(text):
    value = float(text)
    if math.isinf(value):
        raise Invalid('number %s is too large' % text[:40])
    return value


def _exact(text):
    value = int(text)
    if abs(value) > MAX_EXACT_INTEGER:
        raise Invalid('integer %s is outside +-(2**53 - 1)' % text[:40])
    return value


def parse_json(raw):
    """Parse bytes as strict JSON."""
    if raw.startswith(b'\xef\xbb\xbf'):
        raise Invalid('starts with a byte order mark')
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError as exc:
        raise Invalid('not UTF-8 at byte %d' % exc.start)
    try:
        value = json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_no_constant,
                           parse_float=_finite, parse_int=_exact)
    except Invalid:
        raise
    except (ValueError, RecursionError) as exc:
        raise Invalid('not JSON: %s' % exc)
    stack = [(value, 0)]
    while stack:
        item, depth = stack.pop()
        if depth >= MAX_DEPTH:
            raise Invalid('nested deeper than %d levels' % MAX_DEPTH)
        if isinstance(item, str):
            if SURROGATE.search(item):
                raise Invalid('unpaired surrogate escape')
        elif isinstance(item, (list, dict)):
            stack.extend((child, depth + 1) for child in item)
            if isinstance(item, dict):
                stack.extend((child, depth + 1) for child in item.values())
    return value


def load_file(path):
    if os.path.islink(path):
        raise Invalid('symbolic links are not followed')
    with open(path, 'rb') as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise Invalid('larger than %d bytes' % MAX_BYTES)
    return parse_json(raw)


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_integer(value):
    return (isinstance(value, int) and not isinstance(value, bool)
            or isinstance(value, float) and value.is_integer())


def same(a, b):
    """JSON equality: 1 equals 1.0; true never equals 1."""
    if is_number(a) and is_number(b):
        return a == b
    if type(a) is not type(b):
        return False
    if isinstance(a, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def has_duplicates(values):
    return any(same(a, b) for i, a in enumerate(values) for b in values[i + 1:])


def has_type(value, name):
    if name == 'integer':
        return is_integer(value)
    if name == 'number':
        return is_number(value)
    return type(value) is {'null': type(None), 'boolean': bool, 'string': str,
                           'array': list, 'object': dict}[name]


def pointer(path, token):
    return '%s/%s' % (path, str(token).replace('~', '~0').replace('/', '~1'))


# ----------------------------------------------------------------------------- patterns

def compile_pattern(pattern):
    return re.compile(pattern[:-1] + r'\Z')


def pattern_problem(pattern):
    """Return why a pattern is outside the subset, or None when it is inside."""
    if not all(' ' <= c <= '~' for c in pattern):
        return 'use printable ASCII only; write other characters as \\uXXXX'
    if not pattern.startswith('^'):
        return 'must start with ^'
    try:
        end = _alternatives(pattern, 1, False)
        if end < len(pattern) and pattern[end] == ')':
            raise Invalid('unbalanced )')
        if end != len(pattern) - 1:
            raise Invalid('must end with an unescaped $')
        with warnings.catch_warnings():
            warnings.simplefilter('error')
            compile_pattern(pattern)
    except (Invalid, re.error, OverflowError, Warning) as exc:
        return str(exc)
    return None


def _alternatives(p, i, in_group):
    i = _sequence(p, i, in_group)
    while i < len(p) and p[i] == '|':
        if not in_group:
            raise Invalid('| is only allowed inside a group')
        i = _sequence(p, i + 1, in_group)
    return i


def _sequence(p, i, in_group):
    start = i
    while i < len(p) and p[i] not in '|)':
        c = p[i]
        if c == '$':
            if in_group or i != len(p) - 1:
                raise Invalid('$ is only allowed at the end')
            break
        if c == '(':
            if p.startswith('(?:', i):
                i += 3
            elif p.startswith('(?', i):
                raise Invalid('only (...) and (?:...) groups are supported')
            else:
                i += 1
            i = _alternatives(p, i, True)
            if i >= len(p) or p[i] != ')':
                raise Invalid('unbalanced (')
            i += 1
        elif c == '[':
            i = _char_class(p, i)
        elif c == '\\':
            i = _escape(p, i, ESCAPABLE)[1]
        elif c in SYNTAX:
            raise Invalid('%s must be escaped, or is not supported' % c)
        else:
            i += 1
        match = QUANTIFIER.match(p, i)
        if match:
            if match.group(3) and int(match.group(1)) > int(match.group(3)):
                raise Invalid('{n,m} needs n <= m')
            i = match.end()
            if i < len(p) and p[i] in '*+?{':
                raise Invalid('lazy, possessive and stacked quantifiers are not supported')
    if i == start:
        raise Invalid('empty pattern, group or alternative')
    return i


def _escape(p, i, allowed):
    """Parse the escape starting at p[i]; return (code point, next index)."""
    c = p[i + 1:i + 2]
    if c and c in allowed:
        return ord(c), i + 2
    if c == 'u':
        digits = p[i + 2:i + 6]
        if len(digits) == 4 and set(digits) <= HEX:
            code = int(digits, 16)
            if 0xD800 <= code <= 0xDFFF:
                raise Invalid('surrogate escapes are not supported')
            return code, i + 6
    raise Invalid('escape \\%s is not supported' % c)


def _class_atom(p, i):
    if p[i] == '\\':
        return _escape(p, i, ESCAPABLE | {'-'})
    if p[i] in '[]':
        raise Invalid('%s inside a class must be escaped' % p[i])
    return ord(p[i]), i + 1


def _char_class(p, i):
    """Parse [...] starting at p[i]; return the index after the closing ]."""
    i += 1
    if p[i:i + 1] == '^':
        i += 1
    start = i
    while True:
        if i >= len(p):
            raise Invalid('unterminated [')
        if p[i] == ']':
            if i == start:
                raise Invalid('empty character class')
            return i + 1
        if p[i:i + 2] in ('&&', '||', '--', '~~'):
            raise Invalid('%s inside a class is not supported' % p[i:i + 2])
        if p[i] == '-' and i != start and p[i + 1:i + 2] != ']':
            raise Invalid('- inside a class must be first, last or part of a range')
        low, i = _class_atom(p, i)
        if p[i:i + 1] == '-' and p[i + 1:i + 2] not in (']', ''):
            if p[i + 1] == '-':
                raise Invalid('-- inside a class is not supported')
            high, i = _class_atom(p, i + 1)
            if high < low:
                raise Invalid('range out of order in a class')


# ----------------------------------------------------------------------------- schemas

def keyword_problem(key, val, schema, defs):
    """Return why one keyword is outside the subset, or None."""
    if key not in KEYWORDS:
        return 'keyword is not supported'
    if key in ANNOTATIONS:
        return None if isinstance(val, str) else 'must be a string'
    if key == '$ref':
        match = REF.match(val) if isinstance(val, str) else None
        if not match:
            return 'only local references "#/$defs/NAME" are supported'
        return None if match.group(1) in defs else 'no such definition'
    if key in ('then', 'else') and 'if' not in schema:
        return 'needs if in the same schema'
    if key in SUBSCHEMA:
        return None if isinstance(val, (dict, bool)) else 'must be a schema'
    if key == 'properties':
        return None if isinstance(val, dict) else 'must be an object'
    if key == 'allOf':
        return None if isinstance(val, list) and val else 'must be a non-empty array'
    if key == 'type':
        names = val if isinstance(val, list) else [val]
        if names and all(isinstance(n, str) and n in TYPES for n in names) and \
                len(set(names)) == len(names):
            return None
        return 'must be a type name or an array of distinct type names'
    if key == 'enum':
        ok = isinstance(val, list) and val and not has_duplicates(val)
        return None if ok else 'must be a non-empty array of distinct values'
    if key == 'required':
        ok = isinstance(val, list) and all(isinstance(n, str) for n in val) and \
            len(set(val)) == len(val)
        return None if ok else 'must be an array of distinct strings'
    if key in COUNTS:
        return None if is_integer(val) and val >= 0 else 'must be a non-negative integer'
    if key == 'uniqueItems':
        return None if isinstance(val, bool) else 'must be a boolean'
    if key in ('minimum', 'maximum'):
        return None if is_number(val) else 'must be a number'
    if key == 'pattern':
        return pattern_problem(val) if isinstance(val, str) else 'must be a string'
    return None  # const: any JSON value


def check_schema(root):
    """Return the problems that put a schema outside the subset, as 'pointer: problem'."""
    if not isinstance(root, dict):
        return ['(root): a schema file must hold a JSON object']
    problems = []
    if root.get('$schema') != DIALECT:
        problems.append('/$schema: must be %s' % DIALECT)
    defs = root.get('$defs', {})
    if not isinstance(defs, dict):
        problems.append('/$defs: must be an object')
        defs = {}
    problems.extend('%s: use A-Z, a-z, 0-9 and _ in definition names' % pointer('/$defs', n)
                    for n in defs if not DEF_NAME.match(n))
    stack = [(root, '', True)]
    while stack:
        schema, path, at_root = stack.pop()
        if isinstance(schema, bool):
            continue
        if not isinstance(schema, dict):
            problems.append('%s: a schema must be an object or a boolean' % path)
            continue
        for key, val in schema.items():
            here = pointer(path, key)
            if key in ('$schema', '$defs'):
                if not at_root:
                    problems.append('%s: only allowed at the root' % here)
                elif key == '$defs':
                    stack.extend((sub, pointer(here, n), False) for n, sub in defs.items())
                continue
            problem = keyword_problem(key, val, schema, defs)
            if problem:
                problems.append('%s: %s' % (here, problem))
            elif key in SUBSCHEMA:
                stack.append((val, here, False))
            elif key == 'properties':
                stack.extend((sub, pointer(here, n), False) for n, sub in val.items())
            elif key == 'allOf':
                stack.extend((sub, pointer(here, n), False) for n, sub in enumerate(val))
    return problems


class Validator:
    def __init__(self, schema):
        problems = check_schema(schema)
        if problems:
            more = ' (and %d more)' % (len(problems) - 1) if len(problems) > 1 else ''
            raise Invalid(problems[0] + more)
        self.root = schema
        self.defs = schema.get('$defs', {})
        self.patterns = {}

    def errors(self, instance):
        """Return the (keyword, instancePath, message) errors, without duplicates."""
        found = []
        self._check(self.root, instance, '', 'schema', found, 0)
        unique = []
        for item in found:
            if item not in unique:
                unique.append(item)
        return unique

    def is_valid(self, schema, instance, depth):
        found = []
        self._check(schema, instance, '', 'schema', found, depth)
        return not found

    def _check(self, schema, value, path, via, out, depth):
        if depth > MAX_DEPTH:
            raise Invalid('nested deeper than %d levels' % MAX_DEPTH)
        if schema is True:
            return
        if schema is False:
            out.append((via, path, 'not allowed'))
            return
        deeper = depth + 1
        if '$ref' in schema:
            name = REF.match(schema['$ref']).group(1)
            self._check(self.defs[name], value, path, '$ref', out, deeper)
        if 'type' in schema:
            names = schema['type'] if isinstance(schema['type'], list) else [schema['type']]
            if not any(has_type(value, n) for n in names):
                out.append(('type', path, 'expected ' + ' or '.join(names)))
        if 'enum' in schema and not any(same(value, v) for v in schema['enum']):
            out.append(('enum', path, 'not one of the allowed values'))
        if 'const' in schema and not same(value, schema['const']):
            out.append(('const', path, 'not the required value'))
        if isinstance(value, str):
            self._string(schema, value, path, out)
        elif is_number(value):
            if 'minimum' in schema and value < schema['minimum']:
                out.append(('minimum', path, 'less than %s' % schema['minimum']))
            if 'maximum' in schema and value > schema['maximum']:
                out.append(('maximum', path, 'greater than %s' % schema['maximum']))
        elif isinstance(value, list):
            self._array(schema, value, path, out, deeper)
        elif isinstance(value, dict):
            self._object(schema, value, path, out, deeper)
        for sub in schema.get('allOf', ()):
            self._check(sub, value, path, 'allOf', out, deeper)
        if 'if' in schema:
            branch = 'then' if self.is_valid(schema['if'], value, deeper) else 'else'
            if branch in schema:
                self._check(schema[branch], value, path, branch, out, deeper)
        if 'not' in schema and self.is_valid(schema['not'], value, deeper):
            out.append(('not', path, 'matches a schema it must not match'))

    def _string(self, schema, value, path, out):
        if len(value) < schema.get('minLength', 0):
            out.append(('minLength', path, 'shorter than %d' % schema['minLength']))
        if 'maxLength' in schema and len(value) > schema['maxLength']:
            out.append(('maxLength', path, 'longer than %d' % schema['maxLength']))
        if 'pattern' in schema:
            pattern = schema['pattern']
            if pattern not in self.patterns:
                self.patterns[pattern] = compile_pattern(pattern)
            if not self.patterns[pattern].search(value):
                out.append(('pattern', path, 'does not match %s' % pattern))

    def _array(self, schema, value, path, out, depth):
        if len(value) < schema.get('minItems', 0):
            out.append(('minItems', path, 'fewer than %d items' % schema['minItems']))
        if 'maxItems' in schema and len(value) > schema['maxItems']:
            out.append(('maxItems', path, 'more than %d items' % schema['maxItems']))
        if schema.get('uniqueItems') and has_duplicates(value):
            out.append(('uniqueItems', path, 'items are not unique'))
        if 'items' in schema:
            for index, item in enumerate(value):
                self._check(schema['items'], item, pointer(path, index), 'items', out, depth)
        if 'contains' in schema and \
                not any(self.is_valid(schema['contains'], item, depth) for item in value):
            out.append(('contains', path, 'no item matches contains'))

    def _object(self, schema, value, path, out, depth):
        for name in schema.get('required', ()):
            if name not in value:
                out.append(('required', pointer(path, name), 'required property is missing'))
        if len(value) < schema.get('minProperties', 0):
            out.append(('minProperties', path, 'fewer than %d properties' % schema['minProperties']))
        if 'maxProperties' in schema and len(value) > schema['maxProperties']:
            out.append(('maxProperties', path, 'more than %d properties' % schema['maxProperties']))
        properties = schema.get('properties', {})
        for name, item in value.items():
            here = pointer(path, name)
            if name in properties:
                self._check(properties[name], item, here, 'properties', out, depth)
            elif 'additionalProperties' in schema:
                self._check(schema['additionalProperties'], item, here, 'additionalProperties',
                            out, depth)
            if 'propertyNames' in schema and not self.is_valid(schema['propertyNames'], name, depth):
                out.append(('propertyNames', here, 'property name is not allowed'))


# ----------------------------------------------------------------------------- files

def emit(line, stream=None):
    stream = stream or sys.stdout
    text = UNSAFE.sub(lambda m: '\\u%04x' % ord(m.group()), line)
    encoding = getattr(stream, 'encoding', None) or 'utf-8'
    print(text.encode(encoding, 'backslashreplace').decode(encoding), file=stream)


def describe(errors, limit=4):
    parts = ['%s %s (%s)' % (keyword, path or '(root)', message)
             for keyword, path, message in errors[:limit]]
    if len(errors) > limit:
        parts.append('%d more' % (len(errors) - limit))
    return '; '.join(parts)


class Reporter:
    def __init__(self):
        self.checked = 0
        self.failed = 0

    def ok(self, name, note=''):
        self.checked += 1
        emit('ok    %s%s' % (name, ' (%s)' % note if note else ''))

    def fail(self, name, detail):
        self.checked += 1
        self.failed += 1
        emit('FAIL  %s: %s' % (name, detail))


def check_one(validator, path, name, out, expected=None, extra=None):
    """Check one file. expected: None (the file must pass) or the (keyword, path) it must fail
    with. extra: an optional function that returns a problem with valid data, or None."""
    try:
        data = load_file(path)
        errors = validator.errors(data)
    except (Invalid, OSError, RecursionError) as exc:
        out.fail(name, str(exc))
        return
    if expected is None:
        problem = describe(errors) if errors else extra(data) if extra else None
        if problem:
            out.fail(name, problem)
        else:
            out.ok(name)
        return
    got = sorted({(keyword, where) for keyword, where, _ in errors})
    if got == [expected]:
        out.ok(name, 'fails as expected: %s %s' % (expected[0], expected[1] or '(root)'))
    elif not got:
        out.fail(name, 'passes, but must fail with %s %s' % expected)
    else:
        out.fail(name, 'must fail only with %s %s; got %s' % (expected + (describe(errors),)))


def json_files(directory, base, out):
    """Return [(display name, path)] for the JSON files in directory; report anything else."""
    if not os.path.isdir(directory) or os.path.islink(directory):
        return []
    found = []
    for entry in sorted(os.listdir(directory)):
        path = os.path.join(directory, entry)
        name = '%s/%s' % (base, entry)
        if FILE_NAME.match(entry) and os.path.isfile(path) and not os.path.islink(path):
            found.append((name, path))
        else:
            out.fail(name, 'unexpected entry; files are named like lower-case-words.json')
    return found


def load_manifest(path):
    data = load_file(path)
    errors = Validator(MANIFEST_SCHEMA).errors(data)
    if errors:
        raise Invalid(describe(errors))
    return {k: (v['keyword'], v['instancePath']) for k, v in data['cases'].items()}


def check_examples(validator, directory, base, out):
    if not os.path.isdir(directory) or os.path.islink(directory):
        out.fail(base + '/', 'missing; every schema needs valid/ and invalid/ examples')
        return
    for entry in sorted(os.listdir(directory)):
        if entry not in ('valid', 'invalid', 'expected-failures.json'):
            out.fail('%s/%s' % (base, entry), 'unexpected entry')
    manifest = None
    try:
        manifest = load_manifest(os.path.join(directory, 'expected-failures.json'))
    except (Invalid, OSError) as exc:
        out.fail(base + '/expected-failures.json', str(exc))
    else:
        out.ok(base + '/expected-failures.json')
    for kind in ('valid', 'invalid'):
        files = json_files(os.path.join(directory, kind), '%s/%s' % (base, kind), out)
        if not files:
            out.fail('%s/%s/' % (base, kind), 'needs at least one example')
        for name, path in files:
            if kind == 'valid':
                check_one(validator, path, name, out)
            elif manifest is None:
                out.fail(name, 'not checked: expected-failures.json is unusable')
            elif os.path.basename(path) not in manifest:
                out.fail(name, 'not listed in expected-failures.json')
            else:
                check_one(validator, path, name, out, manifest[os.path.basename(path)])
        if kind == 'invalid' and manifest:
            present = {os.path.basename(path) for _, path in files}
            for missing in sorted(set(manifest) - present):
                out.fail('%s/invalid/%s' % (base, missing),
                         'listed in expected-failures.json but missing')


def check_repo(repo, out):
    schema_dir = os.path.join(repo, 'schemas')
    if not os.path.isdir(schema_dir):
        raise UsageError('no schemas/ directory in %s' % repo)
    names, validators = set(), {}
    for entry in sorted(os.listdir(schema_dir)):
        path = os.path.join(schema_dir, entry)
        if entry == 'examples' and os.path.isdir(path) and not os.path.islink(path):
            continue
        match = SCHEMA_FILE.match(entry)
        if not match or not os.path.isfile(path):
            out.fail('schemas/' + entry, 'unexpected entry; schemas are named NAME.schema.json')
            continue
        names.add(match.group(1))
        try:
            validators[match.group(1)] = Validator(load_file(path))
        except (Invalid, OSError) as exc:
            out.fail('schemas/' + entry, str(exc))
        else:
            out.ok('schemas/' + entry)
    if not names:
        raise UsageError('no schemas/*.schema.json in %s' % repo)
    example_dir = os.path.join(schema_dir, 'examples')
    present = set(os.listdir(example_dir)) if os.path.isdir(example_dir) else set()
    for name in sorted(names | present):
        base = 'schemas/examples/' + name
        if name not in names:
            out.fail(base, 'no schemas/%s.schema.json for these examples' % name)
        elif name not in validators:
            out.fail(base + '/', 'not checked: the schema failed')
        else:
            check_examples(validators[name], os.path.join(example_dir, name), base, out)
    check_profiles(repo, validators, out)


def check_profiles(repo, validators, out):
    files = json_files(os.path.join(repo, 'data', 'profiles'), 'data/profiles', out)
    if files and 'profile' not in validators:
        for name, _ in files:
            out.fail(name, 'not checked: schemas/profile.schema.json is missing or failed')
        return
    ids = {os.path.basename(path)[:-5] for _, path in files}
    bases = set()
    for _, path in files:
        try:
            data = load_file(path)
        except (Invalid, OSError):
            continue  # reported by check_one below
        if isinstance(data, dict) and data.get('extends') is None:
            bases.add(os.path.basename(path)[:-5])

    def extra(data, stem):
        if data.get('id') != stem:
            return 'id must equal the file name (%s)' % stem
        parent = data.get('extends')
        if parent is not None and parent not in ids - {stem}:
            return 'extends names a profile that is not in data/profiles'
        if parent is not None and parent not in bases:
            return 'extends must name a base profile (extends null): one level only'
        return None

    for name, path in files:
        stem = os.path.basename(path)[:-5]
        check_one(validators['profile'], path, name, out,
                  extra=lambda data, stem=stem: extra(data, stem))


def check_files(repo, name, files, out):
    path = os.path.join(repo, 'schemas', name + '.schema.json')
    if not SCHEMA_FILE.match(name + '.schema.json') or not os.path.isfile(path):
        raise UsageError('no schemas/%s.schema.json in %s' % (name, repo))
    try:
        validator = Validator(load_file(path))
    except (Invalid, OSError) as exc:
        out.fail('schemas/%s.schema.json' % name, str(exc))
        return
    for file in files:
        check_one(validator, file, file, out)


# ----------------------------------------------------------------------------- self-test

def self_test(out):
    def s(**kw):
        return dict(kw, **{'$schema': DIALECT})

    cases = [
        ('integer rejects true', s(type='integer'), True, {('type', '')}),
        ('integer accepts 1.0', s(type='integer'), 1.0, set()),
        ('number rejects false', s(type='number'), False, {('type', '')}),
        ('const 1 equals 1.0', s(const=1), 1.0, set()),
        ('const false is not 0', s(const=False), 0, {('const', '')}),
        ('enum 1 is not true', s(enum=[1]), True, {('enum', '')}),
        ('enum null', s(enum=[None]), None, set()),
        ('required path', s(required=['a/b']), {}, {('required', '/a~1b')}),
        ('properties false', s(properties={'a': False}), {'a': 1}, {('properties', '/a')}),
        ('additionalProperties false', s(properties={'a': True}, additionalProperties=False),
         {'a': 1, 'b': 2}, {('additionalProperties', '/b')}),
        ('items', s(items={'type': 'string'}), ['x', 1], {('type', '/1')}),
        ('contains', s(contains={'const': 2}), [1, 3], {('contains', '')}),
        ('uniqueItems 1 and 1.0', s(uniqueItems=True), [1, 1.0], {('uniqueItems', '')}),
        ('uniqueItems true and 1', s(uniqueItems=True), [True, 1], set()),
        ('maxLength counts code points', s(maxLength=1), '\U00020bb7', set()),
        ('minimum', s(minimum=1), 0.5, {('minimum', '')}),
        ('maximum ignores strings', s(maximum=1), '5', set()),
        ('then', s(**{'if': {'const': 1}, 'then': {'type': 'string'}}), 1, {('type', '')}),
        ('else', s(**{'if': {'const': 1}, 'else': {'type': 'string'}}), 2, {('type', '')}),
        ('if alone', s(**{'if': {'const': 1}}), 2, set()),
        ('not', s(**{'not': {'type': 'null'}}), None, {('not', '')}),
        ('propertyNames', s(propertyNames={'enum': ['a']}), {'a': 1, 'b': 1},
         {('propertyNames', '/b')}),
        ('$ref', s(**{'$defs': {'d': {'type': 'string'}}, '$ref': '#/$defs/d'}), 1,
         {('type', '')}),
        ('allOf', s(allOf=[{'minProperties': 1}]), {}, {('minProperties', '')}),
        ('pattern end', s(pattern='^[a-z]+$'), 'abc\n', {('pattern', '')}),
        ('pattern escape', s(pattern='^[^\\u0000-\\u001f]*$'), 'a\tb', {('pattern', '')}),
        ('pattern astral', s(pattern='^[^\\u0000-\\u001f]{1}$'), '\U00020bb7', set()),
    ]
    bad = [name for name, schema, value, want in cases
           if {(k, p) for k, p, _ in Validator(schema).errors(value)} != want]
    report_group(out, 'self-test: keywords', len(cases), bad)

    deep = []
    for _ in range(MAX_DEPTH - 1):
        deep = [deep]
    bad_json = [b'{"a": 1, "a": 2}', b'[NaN]', b'[-Infinity]', b'[1e999]', b'"\\ud800"',
                b'\xef\xbb\xbf{}', b'"\xff"', b'"a\nb"', b'{"a": 1,}', b'[1] [2]',
                b'[9007199254740992]', b'[-9007199254740992]', b'[1' + b'0' * 400 + b']',
                b'[' * (MAX_DEPTH + 1) + b']' * (MAX_DEPTH + 1)]
    bad = []
    for raw in bad_json:
        try:
            parse_json(raw)
            bad.append(repr(raw[:30]))
        except Invalid:
            pass
    good_json = [(b'{"a": [1.5, true, null]}', {'a': [1.5, True, None]}),
                 (b'"\\ud83d\\ude00"', '\U0001f600'),
                 (b'[9007199254740991, -9007199254740991]', [MAX_EXACT_INTEGER, -MAX_EXACT_INTEGER]),
                 (b'[' * MAX_DEPTH + b']' * MAX_DEPTH, deep)]
    bad += [repr(raw[:30]) for raw, want in good_json if not same(parse_json(raw), want)]
    report_group(out, 'self-test: strict JSON', len(bad_json) + len(good_json), bad)

    accept = ['^FUX-[A-Z]{2,8}-[0-9]{3}$', '^[a-z0-9]+(?:-[a-z0-9]+)*$',
              '^[A-Za-z0-9._:-]{1,128}$', '^[^/\\\\\\u0000-\\u001f]+(?:/[^/\\\\]+)*$',
              '^\\$\\{[a-z]+\\}$', '^(?:/[^/]*)*$', '^(a|b)?c{2,}$']
    reject = ['abc', '^abc', 'abc$', '^a|b$', '^.$', '^\\d$', '^\\w+$', '^(?=a)a$',
              '^(?P<n>a)$', '^a{2,1}$', '^[]$', '^[^]$', '^[z-a]$', '^a**$', '^a*?$', '^(a$',
              '^a)$', '^\\1$', '^\xe9$', '^\\ud800$', '^[a&&b]$', '^[a--z]$', '^\\$',
              '^a\\-b$', '^}$', '^a{1$', '^$', '^(a|)$', '^a$b$', '^[[]$', '^[a-z-0]$']
    bad = [p for p in accept if pattern_problem(p)]
    bad += [p for p in reject if not pattern_problem(p)]
    report_group(out, 'self-test: pattern subset', len(accept) + len(reject), bad)

    full = s(**{'$defs': {'d': {'type': 'string'}}, '$comment': 'c', 'title': 't',
                'description': 'd', 'type': 'object', 'required': ['a'], 'minProperties': 1,
                'maxProperties': 1, 'properties': {'a': {'$ref': '#/$defs/d', 'minLength': 1,
                                                         'maxLength': 2, 'pattern': '^[a-z]+$'}},
                'additionalProperties': False, 'propertyNames': {'enum': ['a']},
                'allOf': [{'if': {'required': ['a']}, 'then': {'not': {'required': ['b']}},
                           'else': True}],
                'items': {'enum': [1]}, 'contains': {'const': 1}, 'minItems': 0, 'maxItems': 1,
                'uniqueItems': True, 'minimum': 0, 'maximum': 1, 'const': {'a': 'x'}})
    outside = [{'type': 'string'}, s(oneOf=[{}]), s(anyOf=[{}]), s(format='date'),
               s(examples=['x']), s(default=1), s(patternProperties={}), s(items=[{}]),
               s(**{'$id': 'x'}), s(then={}), s(**{'$ref': 'other.json#/$defs/a'}),
               s(**{'$ref': '#/$defs/missing'}), s(properties={'a': {'$defs': {}}}),
               s(properties={'a': 1}), s(type='int'), s(type=['string', 'string']),
               s(minLength=True), s(minLength=-1), s(enum=[]), s(enum=[1, 1.0]),
               s(required=['a', 'a']), s(pattern='^a'), s(allOf=[])]
    bad = [] if not check_schema(full) and not Validator(full).errors({'a': 'x'}) else ['full']
    bad += [json.dumps(x) for x in outside if not check_schema(x)]
    bad += [] if not check_schema(MANIFEST_SCHEMA) else ['manifest schema']
    report_group(out, 'self-test: schema subset', 2 + len(outside), bad)


def report_group(out, name, total, bad):
    if bad:
        out.fail(name, '%d of %d failed: %s' % (len(bad), total, ', '.join(bad)))
    else:
        out.ok(name, '%d cases' % total)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Check the Formosa UX JSON Schemas, their examples and data/profiles.')
    parser.add_argument('--repo', default='.', help='repository root (default: .)')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--self-test', action='store_true', help="run the validator's own tests")
    mode.add_argument('--schema', nargs='+', metavar='ARG',
                      help='NAME FILE...: check FILEs against schemas/NAME.schema.json')
    args = parser.parse_args(argv)
    out = Reporter()
    try:
        if args.self_test:
            self_test(out)
        elif args.schema:
            if len(args.schema) < 2:
                raise UsageError('--schema needs a schema NAME and at least one FILE')
            check_files(args.repo, args.schema[0], args.schema[1:], out)
        else:
            if not os.path.isdir(args.repo):
                raise UsageError('--repo %s is not a directory' % args.repo)
            check_repo(args.repo, out)
    except UsageError as exc:
        parser.error(str(exc))
    emit('# %d checked, %d failed' % (out.checked, out.failed), sys.stderr)
    return 1 if out.failed else 0


if __name__ == '__main__':
    sys.exit(main())
