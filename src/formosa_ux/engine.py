# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Run the rules on one string (schemas-v0.md sections 3.3, 4.2, 4.7; ADR 0006, 0007, 0013)."""

from formosa_ux.ruledata import (NON_PRODUCT_ROLES, ROLE_SOURCE_RANK, SEVERITY_RANK, stricter_fix)


class Result:
    """One finding on a string, before it gets a file position."""
    __slots__ = ('rule', 'start', 'end', 'severity', 'message', 'suggestion', 'fix', 'review',
                 'role', 'role_source', 'switch_value')

    def __init__(self, **kw):
        for name in self.__slots__:
            setattr(self, name, kw[name])


def _cap(severity, ceiling):
    return severity if SEVERITY_RANK[severity] <= SEVERITY_RANK[ceiling] else ceiling


def check_text(ruleset, profile, text, role=None, role_source=None, tier=None,
               disabled=frozenset()):
    """Return the Results for one string, after first_check_only suppression."""
    if role in NON_PRODUCT_ROLES and role_source in ('declared', 'framework'):
        return []
    by_rule = {}
    for rule in ruleset.rules:
        if rule.id in disabled:
            continue
        value = None
        if rule.switch is not None:
            value = profile.value(rule.switch)
            if value is None or rule.value_actions.get(value) != 'check':
                continue  # pending switch or action none: the rule does not run
        severity = rule.severity
        f_role = f_source = None
        if rule.roles is not None:
            known = role is not None and role_source is not None and \
                ROLE_SOURCE_RANK[role_source] >= ROLE_SOURCE_RANK[rule.min_role_source]
            if known:
                if role not in rule.roles:
                    continue
            elif rule.when_role_unknown == 'skip':
                continue
            elif rule.when_role_unknown == 'downgrade':
                severity = 'info'
            if role is not None:
                f_role, f_source = role, role_source
        hits = rule.detector.hits(text, value)
        if not hits:
            continue
        message = rule.value_messages.get(value, rule.message) if value is not None else rule.message
        found = []
        for hit in hits:
            fix = stricter_fix(rule.fix_class, hit.fix)
            sev = severity
            if tier == 'T3':
                # ADR 0007 point 3, schemas-v0.md 3.3: T3 literals are report-only, at most warning.
                fix = 'do_not_modify'
                sev = _cap(sev, 'warning')
            if f_source in ('key', 'heuristic'):
                sev = _cap(sev, 'warning')  # ADR 0006 point 2
            suggestion = hit.suggestion
            if fix == 'safe_autofix':
                review = False
            elif fix == 'suggest':
                review = hit.review or suggestion is None
            else:
                review = True
            found.append(Result(rule=rule, start=hit.start, end=hit.end, severity=sev,
                                message=message, suggestion=suggestion, fix=fix, review=review,
                                role=f_role, role_source=f_source, switch_value=value))
        by_rule[rule.id] = found
    for group in ruleset.groups:
        keeper = next((rid for rid in group if by_rule.get(rid)), None)
        if keeper is not None:
            for rid in group[group.index(keeper) + 1:]:
                by_rule.pop(rid, None)
    out = []
    for rule in ruleset.rules:
        out.extend(by_rule.get(rule.id, ()))
    return out


class LineIndex:
    """Offsets to 1-based (line, column) in code points. Only LF, CRLF and CR break lines
    (schemas-v0.md 7.1), so str.splitlines() is not used."""

    def __init__(self, text):
        starts = [0]
        i, n = 0, len(text)
        while i < n:
            ch = text[i]
            if ch == '\n':
                starts.append(i + 1)
            elif ch == '\r':
                if i + 1 < n and text[i + 1] == '\n':
                    i += 1
                starts.append(i + 1)
            i += 1
        self.starts = starts

    def line_of(self, offset):
        lo, hi = 0, len(self.starts)
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if self.starts[mid] <= offset:
                lo = mid
            else:
                hi = mid
        return lo + 1

    def position(self, offset):
        line = self.line_of(offset)
        return line, offset - self.starts[line - 1] + 1


class Unit:
    """An extracted string: decoded text plus, for each code point, where it sits in the file.

    starts[k] and ends[k] are the file offsets (in code points, BOM removed) of the stored form of
    text[k]; an escape such as \\u4e2d covers all its stored characters.
    """
    __slots__ = ('text', 'starts', 'ends', 'tier', 'key', 'locale', 'role', 'role_source',
                 'kind', 'string_line')

    def __init__(self, text, starts, ends, tier, key=None, locale=None, role=None,
                 role_source=None, kind='string', string_line=None):
        self.text, self.starts, self.ends = text, starts, ends
        self.tier, self.key, self.locale = tier, key, locale
        self.role, self.role_source, self.kind = role, role_source, kind
        self.string_line = string_line

    @classmethod
    def plain(cls, text, base, **kw):
        """A string stored verbatim starting at file offset base."""
        return cls(text, range(base, base + len(text)), range(base + 1, base + len(text) + 1), **kw)

    def span(self, start, end):
        return self.starts[start], self.ends[end - 1]
