#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""
import os
from app import db, create_app


config_name = os.environ.get('FLASK_ENV', 'default')
app = create_app(config_name)

# This is the application object that Passenger uses
application = app

# Create the database tables
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
