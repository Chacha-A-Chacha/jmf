#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, EmailField, TelField, URLField, IntegerField
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms.validators import DataRequired, Length, Email, Optional


class ProjectForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired()])
    phone = StringField('Phone', validators=[DataRequired()])
    company = StringField('Company', validators=[DataRequired()])

    project_title = StringField('Project Title', validators=[DataRequired()])
    project_description = TextAreaField('Project Description', validators=[DataRequired()])
    project_goals = TextAreaField('Project Goals', validators=[DataRequired()])

    target_audience = TextAreaField('Target Audience', validators=[DataRequired()])
    features = TextAreaField('Features', validators=[DataRequired()])
    budget = IntegerField('Estimated Budget', validators=[DataRequired()])
    start_date = StringField('Project Start Date', validators=[DataRequired()])
    end_date = StringField('Project End Date', validators=[DataRequired()])

    languages = StringField('Preferred Programming Languages', validators=[DataRequired()])
    platforms = StringField('Platforms', validators=[DataRequired()])
    frameworks = StringField('Frameworks', validators=[DataRequired()])

    specifications = StringField('Other Technical Specifications', validators=[DataRequired()])
    project_files = FileField('Project Files', validators=[FileRequired(), FileAllowed(['jpg', 'png',
                                                                                        'pdf', 'doc', 'docx'],
                                                                                       'Images and Documents '
                                                                                       'only!')])
    submit = SubmitField('Submit')


class ProjectFormTwo(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=50)])
    email_address = EmailField('Email Address', validators=[DataRequired(), Email()])
    phone_number = TelField('Phone Number', validators=[Optional(), Length(min=10, max=15)])
    company_name = StringField('Company Name', validators=[Optional(), Length(max=100)])
    company_website = URLField('Company Website', validators=[Optional(), Length(max=200)])
    
    project_title = StringField('Project Title or Brief Description', validators=[DataRequired(), Length(max=200)])
    project_scope = TextAreaField('Project Scope', validators=[DataRequired(), Length(max=1000)])
    
    # New fields specifically for design services
    design_preferences = TextAreaField('Design Preferences', validators=[Optional(), Length(max=1000)])
    print_specifications = TextAreaField('Print Specifications', validators=[Optional(), Length(max=1000)])
    
    budget = StringField('Budget', validators=[Optional(), Length(max=50)])
    
    additional_notes = TextAreaField('Additional Notes or Comments', validators=[Optional(), Length(max=1000)])
    
    submit = SubmitField('Request Quote')

