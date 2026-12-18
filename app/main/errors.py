#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Branded error pages for the whole site.
"""

from flask import render_template

from . import main_bp

PAGES = {
    404: ("Page not found", "Sorry, we couldn't find the page you're looking for."),
    405: ("Not allowed", "That action isn't available on this page."),
    500: ("Something went wrong", "We're sorry, something went wrong on our side. Please try again shortly."),
}


def _render(code):
    heading, message = PAGES[code]
    return (
        render_template("errors/error.html", code=code, heading=heading, message=message),
        code,
    )


@main_bp.app_errorhandler(404)
def not_found(error):
    return _render(404)


@main_bp.app_errorhandler(405)
def method_not_allowed(error):
    return _render(405)


@main_bp.app_errorhandler(500)
def internal_error(error):
    return _render(500)
