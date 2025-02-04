#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
This is a docstring. Replace this with a description of your program.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_mail import Mail

from config import config

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()
mail = Mail()

login_manager = LoginManager()
login_manager.login_view = 'auth.login'  # Specify the login view for authentication


def validate_mail_config(app):
    """Validate mail configuration settings."""
    
    if app.config['MAIL_USE_SSL'] and app.config['MAIL_USE_TLS']:
        app.logger.error("Invalid configuration: Cannot use both SSL and TLS simultaneously")
        return False
        
    if app.config['MAIL_USE_SSL'] and app.config['MAIL_PORT'] != 465:
        app.logger.warning(f"Unusual port {app.config['MAIL_PORT']} for SSL (standard is 465)")
        
    if app.config['MAIL_USE_TLS'] and app.config['MAIL_PORT'] != 587:
        app.logger.warning(f"Unusual port {app.config['MAIL_PORT']} for TLS (standard is 587)")
        
    if not app.config['MAIL_USERNAME'] or not app.config['MAIL_PASSWORD']:
        app.logger.error("Mail credentials not configured")
        return False
        
    return True


def create_app(config_name="default"):
    app = Flask(__name__)

    app.config.from_object(config[config_name])
    config[config_name].init_app(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    if not validate_mail_config(app):
        app.logger.error("Mail configuration validation failed!")
    mail.init_app(app)
    
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # Enable SSL if configured
    if app.config['SSL_REDIRECT']:
        from flask_sslify import SSLify
        sslify = SSLify(app)

    # Register blueprints
    from app.api import api_bp as api_blueprint
    app.register_blueprint(api_blueprint)

    from app.auth import auth_bp as auth_blueprint
    app.register_blueprint(auth_blueprint, url_prefix='/auth')

    from app.cms import cms_bp as cms_blueprint
    app.register_blueprint(cms_blueprint, url_prefix='/cms')

    from app.main import main_bp as main_blueprint
    app.register_blueprint(main_blueprint)

    return app
