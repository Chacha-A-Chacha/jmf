#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
"""

from datetime import datetime
from app import db

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone_number = db.Column(db.String(15), nullable=False)
    service_type = db.Column(db.String(50))
    project_date = db.Column(db.String(50))
    budget_range = db.Column(db.String(50))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='new')

