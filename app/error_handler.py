#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Custom Error Handler for JMF Media
Provides template-based error logging and email notifications
"""

import logging
import sys
import traceback
from datetime import datetime
from threading import Thread

from flask import has_request_context, request
from flask_mail import Message


class TemplatedSMTPHandler(logging.Handler):
    """
    Custom logging handler that sends error emails using Jinja2 templates
    """

    def __init__(self, app, mail, template_name="emails/error_log"):
        """
        Initialize the templated SMTP handler

        Args:
            app: Flask application instance
            mail: Flask-Mail instance
            template_name: Base name of the email template (without extension)
        """
        super().__init__()
        self.app = app
        self.mail = mail
        self.template_name = template_name

    def emit(self, record):
        """
        Emit a log record by sending an email with the error details

        Args:
            record: LogRecord instance
        """
        try:
            # Get error information
            error_info = self._extract_error_info(record)

            # Send email in background thread
            self._send_error_email(error_info)

        except Exception as e:
            # Don't let email errors break the application
            self.handleError(record)
            print(f"Error in TemplatedSMTPHandler: {str(e)}", file=sys.stderr)

    def _extract_error_info(self, record):
        """
        Extract comprehensive error information from log record

        Args:
            record: LogRecord instance

        Returns:
            dict: Dictionary containing error details
        """
        error_info = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC"),
            "severity": record.levelname,
            "error_type": record.exc_info[0].__name__ if record.exc_info else "Unknown",
            "error_message": record.getMessage(),
            "traceback": self.format(record),
            "environment": self.app.config.get("ENV", "production").upper(),
            "error_id": f"{record.created}-{record.thread}",
        }

        # Add request information if available
        if has_request_context():
            error_info["request_info"] = {
                "url": request.url,
                "method": request.method,
                "remote_addr": request.remote_addr,
                "user_agent": request.headers.get("User-Agent", "N/A"),
                "referrer": request.referrer or "Direct",
            }

        # Add user information if available (for future authentication)
        # error_info['user_info'] = {
        #     'user_id': current_user.id if current_user.is_authenticated else 'Anonymous',
        #     'session_id': session.get('_id', 'N/A'),
        # }

        return error_info

    def _send_error_email(self, error_info):
        """
        Send error email using templates

        Args:
            error_info: Dictionary containing error details
        """
        # Import here to avoid circular imports
        from flask import render_template

        with self.app.app_context():
            try:
                # Get recipients
                recipients = self.app.config.get("SALES_TEAM_EMAILS", [])
                if isinstance(recipients, str):
                    recipients = [recipients]

                # Create message
                msg = Message(
                    subject=f"{self.app.config.get('MAIL_SUBJECT_PREFIX', 'JMF Media')} - Application Error",
                    sender=self.app.config.get("MAIL_SENDER"),
                    recipients=recipients,
                )

                # Render templates
                try:
                    msg.html = render_template(
                        f"{self.template_name}.html", **error_info
                    )
                except Exception as e:
                    self.app.logger.warning(
                        f"Error rendering HTML error template: {str(e)}"
                    )
                    msg.html = None

                try:
                    msg.body = render_template(
                        f"{self.template_name}.txt", **error_info
                    )
                except Exception as e:
                    self.app.logger.warning(
                        f"Error rendering text error template: {str(e)}"
                    )
                    # Fallback to basic text
                    msg.body = f"""
JMF Media - Application Error

Timestamp: {error_info["timestamp"]}
Error: {error_info["error_message"]}

Stack Trace:
{error_info["traceback"]}
"""

                # Send email in background thread
                Thread(target=self._send_async, args=(self.app, msg)).start()

            except Exception as e:
                self.app.logger.error(f"Failed to send error email: {str(e)}")

    def _send_async(self, app, msg):
        """
        Send email asynchronously

        Args:
            app: Flask application instance
            msg: Flask-Mail Message instance
        """
        with app.app_context():
            try:
                self.mail.send(msg)
                app.logger.info(f"Error notification sent to {msg.recipients}")
            except Exception as e:
                app.logger.error(f"Failed to send error email: {str(e)}")


def setup_error_logging(app, mail):
    """
    Setup error logging with email notifications

    Args:
        app: Flask application instance
        mail: Flask-Mail instance
    """
    # Only enable email error logging in production
    if not app.debug and not app.testing:
        # Create and configure the templated handler
        error_handler = TemplatedSMTPHandler(app, mail)
        error_handler.setLevel(logging.ERROR)

        # Create formatter for stack traces
        formatter = logging.Formatter("""
%(levelname)s in %(module)s [%(pathname)s:%(lineno)d]:
%(message)s
""")
        error_handler.setFormatter(formatter)

        # Add handler to app logger
        app.logger.addHandler(error_handler)
        app.logger.info("Error email notifications enabled")


def log_exception(app, exception, additional_info=None):
    """
    Manually log an exception with optional additional context

    Args:
        app: Flask application instance
        exception: Exception instance
        additional_info: Optional dict with additional context
    """
    app.logger.error(
        f"Exception occurred: {str(exception)}",
        exc_info=sys.exc_info(),
        extra={"additional_info": additional_info},
    )


def test_error_logging(app, mail):
    """
    Test the error logging system by triggering a test error

    Args:
        app: Flask application instance
        mail: Flask-Mail instance

    Returns:
        dict: Result of the test
    """
    try:
        # Create a test error
        with app.app_context():
            app.logger.error(
                "Test error notification from JMF Media error logging system",
                exc_info=False,
            )

            # Try to create a real exception for testing
            try:
                # This will raise a ZeroDivisionError
                result = 1 / 0
            except Exception as e:
                app.logger.error(f"Test exception: {str(e)}", exc_info=True)

        return {
            "success": True,
            "message": "Test error logged and email should be sent shortly",
        }

    except Exception as e:
        return {"success": False, "message": f"Error during test: {str(e)}"}
