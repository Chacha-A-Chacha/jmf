#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
CMS routes.
"""
from . import cms_bp


@cms_bp.route('/cms', methods=['GET', 'POST'])
def articles():
    return "articles"
