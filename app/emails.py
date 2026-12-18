#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
This script contains utility functions for sending emails asynchronously using Flask-Mail.
"""

from threading import Thread
from flask import current_app, render_template
from flask_mail import Message
from jinja2 import TemplateNotFound
from time import sleep
from . import mail
import smtplib
import ssl

def test_email_connection():
    """
    Test the email server connection and configuration.
    Returns a tuple (bool, str) indicating success/failure and details.
    """
    app = current_app._get_current_object()
    
    try:
        # Log the current email configuration
        app.logger.info("Testing email configuration:")
        app.logger.info(f"MAIL_SERVER: {app.config['MAIL_SERVER']}")
        app.logger.info(f"MAIL_PORT: {app.config['MAIL_PORT']}")
        app.logger.info(f"MAIL_USE_TLS: {app.config['MAIL_USE_TLS']}")
        app.logger.info(f"MAIL_USE_SSL: {app.config['MAIL_USE_SSL']}")
        app.logger.info(f"MAIL_USERNAME: {app.config['MAIL_USERNAME']}")
        
        if app.config['MAIL_USE_SSL']:
            # Test SSL Connection
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(app.config['MAIL_SERVER'], 
                                app.config['MAIL_PORT'], 
                                context=context) as server:
                server.login(app.config['MAIL_USERNAME'], 
                           app.config['MAIL_PASSWORD'])
                app.logger.info("SSL connection test successful")
                return True, "SSL connection successful"
                
        elif app.config['MAIL_USE_TLS']:
            # Test TLS Connection
            with smtplib.SMTP(app.config['MAIL_SERVER'], 
                            app.config['MAIL_PORT']) as server:
                server.starttls()
                server.login(app.config['MAIL_USERNAME'], 
                           app.config['MAIL_PASSWORD'])
                app.logger.info("TLS connection test successful")
                return True, "TLS connection successful"
                
    except smtplib.SMTPAuthenticationError as e:
        error_msg = f"Authentication failed: {str(e)}"
        app.logger.error(error_msg)
        return False, error_msg
        
    except smtplib.SMTPConnectError as e:
        error_msg = f"Connection failed: {str(e)}"
        app.logger.error(error_msg)
        return False, error_msg
        
    except ssl.SSLError as e:
        error_msg = f"SSL/TLS error: {str(e)}"
        app.logger.error(error_msg)
        return False, error_msg
        
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        app.logger.error(error_msg)
        return False, error_msg

def send_async_email(app, msg):
    with app.app_context():
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Test connection before sending
                connection_success, connection_msg = test_email_connection()
                if not connection_success:
                    app.logger.error(f"Connection test failed: {connection_msg}")
                    raise Exception(connection_msg)
                
                mail.send(msg)
                app.logger.info(f"Email sent successfully to {msg.recipients}")
                return
            except Exception as e:
                app.logger.error(
                    f"Failed to send email to {msg.recipients}: {str(e)} (Attempt {attempt + 1} of {max_retries})")
                if attempt < max_retries - 1:
                    sleep(2 ** attempt)  # Exponential backoff
                else:
                    app.logger.error(f"All attempts to send email to {msg.recipients} have failed.")
                    app.logger.error(f"Final error: {str(e)}")


def send_email(to, subject, template, **kwargs):
    """
    Send an email with both HTML and text versions.
    
    Args:
        to: Recipient email or list of emails
        subject: Email subject
        template: Template name (without extension)
        **kwargs: Template variables
    """
    app = current_app._get_current_object()

    # Handle both single recipient and list of recipients
    if isinstance(to, str):
        recipients = [to]
    elif isinstance(to, list):
        recipients = to
    else:
        error_msg = "'to' parameter must be a string or list of strings"
        app.logger.error(error_msg)
        raise ValueError(error_msg)

    try:
        msg = Message(app.config['MAIL_SUBJECT_PREFIX'] + ' ' + subject,
                     sender=app.config['MAIL_SENDER'], 
                     recipients=recipients)

        # Render the text body
        try:
            msg.body = render_template(template + '.txt', **kwargs)
        except TemplateNotFound:
            app.logger.warning(f"Text template not found: {template}.txt")
            msg.body = "Text template not found."

        # Render the HTML body
        try:
            msg.html = render_template(template + '.html', **kwargs)
        except TemplateNotFound:
            app.logger.warning(f"HTML template not found: {template}.html")
            msg.html = None

        # Start a new thread to send the email asynchronously
        thr = Thread(target=send_async_email, args=[app, msg])
        thr.start()
        return thr

    except Exception as e:
        app.logger.error(f"Error preparing email: {str(e)}")
        raise
    