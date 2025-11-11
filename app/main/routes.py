#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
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
    request,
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
            contact = Contact(
                first_name=form.first_name.data,
                last_name=form.last_name.data,
                email=form.email.data,
                phone_number=form.phone_number.data,
                service_type=form.service_type.data,
                project_date=form.project_date.data,
                budget_range=form.budget_range.data,
                message=form.message.data,
            )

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

    return render_template("contact_us.html", form=form, title="Contact Us - JMF Media")


@main_bp.route("/get_a_quote", methods=["GET", "POST"])
def get_a_quote():
    return redirect(url_for("main.contact_us"))


@main_bp.route("/test_email")
def test_email():
    # Define recipients directly as a list
    recipient_emails = ["admin@example.com", "admin@example.com"]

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
            "admin@example.com",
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
    success, message = test_email_connection()
    return {"success": success, "message": message}


@main_bp.route("/robots.txt")
def robots():
    """Serve robots.txt file for search engine crawlers"""
    return send_from_directory(
        os.path.join(current_app.root_path, "static"),
        "robots.txt",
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
