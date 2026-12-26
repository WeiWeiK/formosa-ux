# SPDX-FileCopyrightText: 2026 LambertWayne Tech Ltd.
# SPDX-License-Identifier: MIT
"""Formosa UX preview checker for zh-TW product UI text (standard library only, ADR 0004)."""

# PEP 440 form for packaging; report_version() gives the SemVer form the report schema wants.
__version__ = '0.1.0.dev0'


def report_version():
    base, _, dev = __version__.partition('.dev')
    return base + ('-dev.' + dev if dev else '')
