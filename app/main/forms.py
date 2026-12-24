#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Quote request form: the few fields we need to reply, nothing more.
"""
import re

from flask_wtf import FlaskForm
from wtforms import DateField, SelectField, StringField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, Optional, ValidationError

from ..content import SERVICE_CHOICES


class ContactForm(FlaskForm):
    name = StringField(
        "Your name",
        validators=[DataRequired("Please tell us your name."), Length(min=2, max=100)],
        render_kw={"autocomplete": "name", "placeholder": "e.g. Wanjiru Kamau"},
    )
    phone_number = StringField(
        "Phone / WhatsApp",
        validators=[DataRequired("We need a number to reach you.")],
        render_kw={"autocomplete": "tel", "inputmode": "tel", "placeholder": "e.g. 0712 345 678"},
    )
    email = StringField(
        "Email",
        validators=[DataRequired("Please add your email."), Email("That email doesn't look right.")],
        render_kw={"autocomplete": "email", "inputmode": "email", "placeholder": "you@example.com"},
    )
    service_type = SelectField(
        "What do you need?",
        choices=[("", "Choose a service")] + SERVICE_CHOICES,
        validators=[DataRequired("Please choose a service.")],
    )
    project_date = DateField("Event date (if known)", validators=[Optional()])
    message = TextAreaField(
        "Anything else? (optional)",
        validators=[Optional(), Length(max=1000)],
        render_kw={"rows": 3, "placeholder": "Venue, number of guests, what you have in mind\u2026"},
    )

    def clean_phone(self):
        return re.sub(r"[\s\-()]", "", self.phone_number.data or "")

    def validate_phone_number(self, field):
        if not re.fullmatch(r"\+?\d{9,14}", self.clean_phone()):
            raise ValidationError("Please enter a valid phone number, e.g. 0712 345 678.")
