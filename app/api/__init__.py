#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""
from flask import Blueprint

api_bp = Blueprint('api', __name__)

from . import routes