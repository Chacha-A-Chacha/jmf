#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Public site pages, contact form handling and crawler files.
"""

# from flask_login import login_required, current_user
# from flask_sqlalchemy import get_debug_queries
import os
from datetime import datetime

from flask import (
    current_app,
    flash,
    redirect,
    render_template,
    send_from_directory,
    url_for,
)

from app import db

from .. import login_manager
from ..emails import send_email, test_email_connection
from ..models import Contact
from . import main_bp
from .forms import ContactForm


@login_manager.user_loader
def load_user(user_id):
    # Load the user based on the user ID (usually from the session)
    # return User.query.get(int(user_id))
    pass


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/services")
def services():
    return render_template("services.html")


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")


@main_bp.route("/contact_us", methods=["GET", "POST"])
def contact_us():
    form = ContactForm()

    if form.validate_on_submit():
        try:
            # Create new contact entry
            contact = Contact()
            contact.first_name = form.first_name.data
            contact.last_name = form.last_name.data
            contact.email = form.email.data
            contact.phone_number = form.phone_number.data
            contact.service_type = form.service_type.data
            contact.project_date = form.project_date.data
            contact.budget_range = form.budget_range.data
            contact.message = form.message.data

            # Save to database
            db.session.add(contact)
            db.session.commit()

            salesteam_emails = current_app.config["SALES_TEAM_EMAILS"]
            print(salesteam_emails)

            # Send notification email to admins
            admin_emails = salesteam_emails
            send_email(
                to=admin_emails,
                subject="New Contact Form Submission",
                template="emails/contact_notification",
                contact=contact,
                current_year=datetime.now().year,
            )

            # Send confirmation email to user
            send_email(
                to=contact.email,
                subject="Thank you for contacting JMF Media",
                template="emails/contact_confirmation",
                user_name=f"{contact.first_name} {contact.last_name}",
                current_year=datetime.now().year,
            )

            flash(
                "Thank you for your message! We will get back to you soon.", "success"
            )
            return redirect(url_for("main.contact_us"))

        except Exception as e:
            db.session.rollback()
            flash("An error occurred. Please try again.", "error")
            print(f"Error processing contact form: {str(e)}")
            return redirect(url_for("main.contact_us"))

    return render_template("contact_us.html", form=form, title="Contact Us - JMF Media")


@main_bp.route("/get_a_quote", methods=["GET", "POST"])
def get_a_quote():
    return redirect(url_for("main.contact_us"))


@main_bp.route("/test_flash")
def test_flash():
    """Test route to verify flash modal is working"""
    flash("This is a test success message!", "success")
    return redirect(url_for("main.index"))


@main_bp.route("/test_flash_error")
def test_flash_error():
    """Test route to verify flash modal error state"""
    flash("This is a test error message!", "error")
    return redirect(url_for("main.index"))


@main_bp.route("/test_email")
def test_email():
    # Define recipients directly as a list
    recipient_emails = current_app.config.get("ADMIN")

    try:
        send_email(
            to=recipient_emails,  # Pass the list directly
            subject="Test Email",
            template="emails/test_email",  # Ensure this template exists
            user_name="Test User",  # Any additional context data your template needs
        )
        return "Test email sent successfully!"
    except Exception as e:
        return f"Failed to send test email: {e}"


@main_bp.route("/test-email")
def send_test_email():
    try:
        send_email(
            current_app.config.get("ADMIN"),
            "Test Email",
            "emails/test_email",
            name="Test User",
        )
        return "Test email sent!"
    except Exception as e:
        current_app.logger.error(f"Failed to send test email: {str(e)}")
        return f"Failed to send test email: {str(e)}"


@main_bp.route("/test_email_config")
def test_email_config():
    result = test_email_connection()
    if result is None:
        return {"success": False, "message": "Email connection test returned no result"}
    success, message = result
    return {"success": success, "message": message}


@main_bp.route("/robots.txt")
def robots():
    """Serve robots.txt file for search engine crawlers"""
    return send_from_directory(
        os.path.join(current_app.root_path, "static"),
        "robots.txt",
        mimetype="text/plain",
    )


@main_bp.route("/humans.txt")
def humans():
    """Serve humans.txt crediting the people who built the site"""
    return send_from_directory(
        os.path.join(current_app.root_path, "static"),
        "humans.txt",
        mimetype="text/plain",
    )


@main_bp.route("/llms.txt")
def llms():
    """Serve llms.txt describing the site for AI crawlers"""
    return send_from_directory(
        os.path.join(current_app.root_path, "static"),
        "llms.txt",
        mimetype="text/plain",
    )


@main_bp.route("/sitemap.xml")
def sitemap():
    """Serve sitemap.xml file for search engines"""
    return send_from_directory(
        os.path.join(current_app.root_path, "static"),
        "sitemap.xml",
        mimetype="application/xml",
    )


@main_bp.route("/test_error")
def test_error():
    """Test endpoint to trigger an error for testing error logging"""
    # This will raise a ZeroDivisionError
    result = 1 / 0
    return "This should never be reached"


@main_bp.route("/test_error_logging")
def test_error_logging():
    """Test the error logging system with a custom error"""
    from app import mail
    from app.error_handler import test_error_logging

    result = test_error_logging(current_app, mail)
    return result


@main_bp.route("/test_custom_error")
def test_custom_error():
    """Test endpoint with a more realistic error scenario"""
    try:
        # Simulate a database error
        user_data = None
        name = user_data["name"]  # This will raise TypeError
    except Exception as e:
        current_app.logger.error(
            f"Failed to retrieve user data: {str(e)}", exc_info=True
        )
        return {
            "success": False,
            "message": "An error occurred and has been logged",
        }, 500
