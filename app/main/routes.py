#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""

from flask import current_app, render_template, redirect, url_for, flash, request
# from flask_login import login_required, current_user
# from flask_sqlalchemy import get_debug_queries
# from . import main
from .forms import ProjectFormTwo
from .. import db
from ..models import Project
from ..emails import send_email


from . import main_bp
from .. import login_manager


@login_manager.user_loader
def load_user(user_id):
    # Load the user based on the user ID (usually from the session)
    # return User.query.get(int(user_id))
    pass


@main_bp.route("/")
def index():

    images = [
        "images/novo.jpg",
        "images/onegrand_3D.jpg",
        "images/mugs.jpg",
        "images/pens_gbs.jpg",
        "images/sterling_capital.jpg",
    ]
    return render_template("index.html", images=images)


@main_bp.route("/services")
def services():
    return render_template("services.html")


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")


@main_bp.route("/start_your_project", methods=['GET', 'POST'])
def start_your_project():
    """
    This route handles both displaying the project form and processing form submissions.
    When accessed via GET, it renders the form template.
    When accessed via POST, it validates and processes the submitted form data.
    """
    form = ProjectFormTwo()
    if form.validate_on_submit():
        # Save form data to database
        project = Project(
            full_name=form.full_name.data,
            email_address=form.email_address.data,
            phone_number=form.phone_number.data,
            company_name=form.company_name.data,
            company_website=form.company_website.data,
            project_title=form.project_title.data,
            project_scope=form.project_scope.data,
            project_timeline=form.project_timeline.data,
            budget=form.budget.data,
            design_preferences=form.design_preferences.data,  # New field for design preferences
            print_specifications=form.print_specifications.data,  # New field for print specifications
            additional_notes=form.additional_notes.data,
        )
        db.session.add(project)
        db.session.commit()

        # Send an email to the sales team
        try:
            recipient = 'sales@example.com'  # Replace with your sales team email
            subject = f'New Project Submission: {project.project_title}'
            body = f"""
            New project submission received:

            Full Name: {project.full_name}
            Email Address: {project.email_address}
            Phone Number: {project.phone_number}
            Company Name: {project.company_name}
            Company Website: {project.company_website}
            Project Title: {project.project_title}
            Project Scope: {project.project_scope}
            Project Timeline: {project.project_timeline}
            Budget: {project.budget}
            Design Preferences: {project.design_preferences}  # New field
            Print Specifications: {project.print_specifications}  # New field
            Additional Notes: {project.additional_notes}
            """
            send_email(to=recipient, subject=subject, template='email/test_email', body=body)

            # Flash success message
            flash('Project information submitted and email sent successfully!', 'success') 
        except Exception as e:
            # Flash error message
            flash(f'Project information submitted but failed to send email: {e}', 'error')

        return redirect(url_for('start_your_project'))
    
    # Render the form template on GET request or if the form is invalid
    return render_template("start_your_project.html", form=form)



@main_bp.route('/test_email')
def test_email():
    # Define recipients directly as a list
    recipient_emails = ['admin@example.com', 'admin@example.com']
    
    try:
        send_email(    
            to=recipient_emails,  # Pass the list directly
            subject='Test Email',
            template='emails/test_email',  # Ensure this template exists
            user_name='Test User'  # Any additional context data your template needs
        )
        return 'Test email sent successfully!'
    except Exception as e:
        return f'Failed to send test email: {e}'


@main_bp.route('/test-email')
def send_test_email():
    try:
        send_email('admin@example.com', 'Test Email', 'emails/test_email', name='Test User')
        return 'Test email sent!'
    except Exception as e:
        current_app.logger.error(f"Failed to send test email: {str(e)}")
        return f"Failed to send test email: {str(e)}"
