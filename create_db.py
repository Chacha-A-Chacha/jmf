#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from app import db, create_app

app = create_app('production')
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
