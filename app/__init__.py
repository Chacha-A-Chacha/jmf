#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Application factory: creates the Flask app, extensions and blueprints.
"""

from datetime import datetime

from flask import Flask
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from config import config

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()
mail = Mail()

login_manager = LoginManager()
login_manager.login_view = "auth.login"  # type: ignore[assignment]  # Specify the login view for authentication


def validate_mail_config(app):
    """Validate mail configuration settings."""
    app.logger.info("Starting mail configuration validation...")

    # Log current settings
    app.logger.info("Current Mail Settings:")
    app.logger.info(
        f"MAIL_USE_SSL: {app.config['MAIL_USE_SSL']} (type: {type(app.config['MAIL_USE_SSL'])})"
    )
    app.logger.info(
        f"MAIL_USE_TLS: {app.config['MAIL_USE_TLS']} (type: {type(app.config['MAIL_USE_TLS'])})"
    )

    # Convert string 'true'/'false' to boolean if needed
    if isinstance(app.config["MAIL_USE_SSL"], str):
        app.config["MAIL_USE_SSL"] = app.config["MAIL_USE_SSL"].lower() in [
            "true",
            "on",
            "1",
        ]
    if isinstance(app.config["MAIL_USE_TLS"], str):
        app.config["MAIL_USE_TLS"] = app.config["MAIL_USE_TLS"].lower() in [
            "true",
            "on",
            "1",
        ]

    if app.config["MAIL_USE_SSL"] and app.config["MAIL_USE_TLS"]:
        app.logger.error(
            "Invalid configuration: Cannot use both SSL and TLS simultaneously"
        )
        # Instead of returning False, let's fix it
        app.logger.info(
            "Automatically fixing configuration: Disabling TLS, using SSL only"
        )
        app.config["MAIL_USE_TLS"] = False

    if app.config["MAIL_USE_SSL"] and app.config["MAIL_PORT"] != 465:
        app.logger.warning(
            f"Unusual port {app.config['MAIL_PORT']} for SSL (standard is 465)"
        )
        app.logger.info("Setting port to 465 for SSL")
        app.config["MAIL_PORT"] = 465

    if not app.config["MAIL_USERNAME"] or not app.config["MAIL_PASSWORD"]:
        app.logger.error("Mail credentials not configured")
        return False

    # Log final configuration after fixes
    app.logger.info("Final mail configuration:")
    app.logger.info(f"MAIL_SERVER: {app.config['MAIL_SERVER']}")
    app.logger.info(f"MAIL_PORT: {app.config['MAIL_PORT']}")
    app.logger.info(f"MAIL_USE_SSL: {app.config['MAIL_USE_SSL']}")
    app.logger.info(f"MAIL_USE_TLS: {app.config['MAIL_USE_TLS']}")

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

    # Register context processor for template globals
    @app.context_processor
    def inject_template_vars():
        """Inject template variables available across all templates."""
        return {
            "current_year": datetime.now().year,
            "company_name": "Joy Made Familiar Media",
            "company_short_name": "JMF Media",
            "company_email": "zoomin@jmf.co.ke",
            "company_phones": ["+254 708 627 567", "+254 733 507 759"],
            "company_location": "Garden Estate, Nairobi, Kenya",
            "company_address_full": "Garden Estate, Garden Court No. B32, 2nd Ave",
            "company_address_street": "Garden Court No. B32, 2nd Ave",
            "company_address_area": "Garden Estate",
            "company_city": "Nairobi",
            "company_country": "Kenya",
        }

    # Register blueprints
    from app.api import api_bp as api_blueprint

    app.register_blueprint(api_blueprint)

    from app.auth import auth_bp as auth_blueprint

    app.register_blueprint(auth_blueprint, url_prefix="/auth")

    from app.cms import cms_bp as cms_blueprint

    app.register_blueprint(cms_blueprint, url_prefix="/cms")

    from app.main import main_bp as main_blueprint

    app.register_blueprint(main_blueprint)

    # Setup error logging with email notifications (production only)
    from app.error_handler import setup_error_logging

    setup_error_logging(app, mail)

    return app
