#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This script contains utility functions for sending emails asynchronously using Flask-Mail.
"""

from threading import Thread
from flask import current_app, render_template
from flask_mail import Message
from jinja2 import TemplateNotFound
from time import sleep
from . import mail


def send_async_email(app, msg):
    with app.app_context():
        max_retries = 3
        for attempt in range(max_retries):
            try:
                mail.send(msg)
                app.logger.info(f"Email sent to {msg.recipients}")
                return
            except Exception as e:
                app.logger.error(
                    f"Failed to send email to {msg.recipients}: {str(e)} (Attempt {attempt + 1} of {max_retries})")
                if attempt < max_retries - 1:
                    sleep(2 ** attempt)  # Exponential backoff
                else:
                    app.logger.error(f"All attempts to send email to {msg.recipients} have failed.")


def send_email(to, subject, template, **kwargs):
    app = current_app._get_current_object()

    # Handle both single recipient and list of recipients
    if isinstance(to, str):
        recipients = [to]
    elif isinstance(to, list):
        recipients = to
    else:
        raise ValueError("'to' parameter must be a string or list of strings")


    msg = Message(app.config['MAIL_SUBJECT_PREFIX'] + ' ' + subject,
                  sender=app.config['MAIL_SENDER'], recipients=recipients)

    # Render the text body
    try:
        msg.body = render_template(template + '.txt', **kwargs)
    except TemplateNotFound:
        msg.body = "Text template not found."

    # Render the HTML body, if available
    try:
        msg.html = render_template(template + '.html', **kwargs)
    except TemplateNotFound:
        msg.html = None

    # Start a new thread to send the email asynchronously
    thr = Thread(target=send_async_email, args=[app, msg])
    thr.start()
    return thr
