#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
JMF Media Flask Application
"""
import os
from app import db, create_app

# Get configuration from environment or use default
config_name = os.environ.get('FLASK_ENV', 'default')
app = create_app(config_name)

# This is the application object that Passenger uses
application = app


def init_db():
    with app.app_context():
        print("Creating database tables...")
        try:
            db.create_all()
            print("Database tables created successfully!")
        except Exception as e:
            print(f"Error creating database tables: {e}")


if __name__ == '__main__':
    init_db()  # Initialize database tables
    app.run(host='0.0.0.0', port=5000)
