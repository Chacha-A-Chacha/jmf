#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
"""

from datetime import datetime

from . import db

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(50), nullable=False)
    email_address = db.Column(db.String(100), nullable=False)
    phone_number = db.Column(db.String(15), nullable=False)
    company_name = db.Column(db.String(50), nullable=False)
    company_website = db.Column(db.String(100))
    project_title = db.Column(db.String(100), nullable=False)
    project_scope = db.Column(db.Text, nullable=False)
    project_timeline = db.Column(db.String(50))
    budget = db.Column(db.String(20))
    technology_stack = db.Column(db.Text)
    hosting_preferences = db.Column(db.Text)
    integration_needs = db.Column(db.Text)
    additional_notes = db.Column(db.Text)

    def __init__(self, full_name, email_address, phone_number, company_name, company_website, project_title, project_scope, project_timeline, budget, technology_stack, hosting_preferences, integration_needs, additional_notes):
        self.full_name = full_name
        self.email_address = email_address
        self.phone_number = phone_number
        self.company_name = company_name
        self.company_website = company_website
        self.project_title = project_title
        self.project_scope = project_scope
        self.project_timeline = project_timeline
        self.budget = budget
        self.technology_stack = technology_stack
        self.hosting_preferences = hosting_preferences
        self.integration_needs = integration_needs
        self.additional_notes = additional_notes
