#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""
from . import cms_bp


@cms_bp.route('/cms', methods=['GET', 'POST'])
def articles():
    return "articles"
