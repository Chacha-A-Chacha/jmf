#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Contact form fields and validation.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, Length, ValidationError
import re


class ContactForm(FlaskForm):
    first_name = StringField('First Name', 
        validators=[DataRequired(), Length(min=2, max=50)])
    last_name = StringField('Last Name', 
        validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField('Email', 
        validators=[DataRequired(), Email()], 
        render_kw={"placeholder": "eg. mosesmaina@gmail.com"})
    phone_number = StringField('Phone Number',
        validators=[DataRequired(), Length(min=10, max=15)],
        render_kw={"placeholder": "eg. +254712345678"})
    service_type = SelectField('Service Type',
        choices=[
            ('', 'Select Service Type'),
            ('photography', 'Photography'),
            ('videography', 'Videography'),
            ('drone', 'Drone Services'),
            ('design', 'Design Services'),
            ('other', 'Other')
        ])
    project_date = StringField('Project Date')
    budget_range = SelectField('Budget Range',
        choices=[
            ('', 'Select Budget Range'),
            ('under_50k', 'Under 50,000 KES'),
            ('50k_100k', '50,000 - 100,000 KES'),
            ('100k_200k', '100,000 - 200,000 KES'),
            ('above_200k', 'Above 200,000 KES')
        ])
    message = TextAreaField('Message',
        validators=[DataRequired(), Length(min=10, max=1000)])

    def validate_phone_number(self, field):
        pattern = re.compile(r'^\+?1?\d{9,15}$')
        if not pattern.match(field.data):
            raise ValidationError('Invalid phone number format')
        