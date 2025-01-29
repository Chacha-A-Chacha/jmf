#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""

from flask import Blueprint

auth_bp = Blueprint('auth', __name__)

from . import routes