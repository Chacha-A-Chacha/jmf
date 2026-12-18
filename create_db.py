#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""Create the database tables."""

from app import db, create_app

app = create_app('production')
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
