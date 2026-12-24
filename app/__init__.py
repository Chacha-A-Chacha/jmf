#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Application factory: creates the Flask app, extensions and blueprints.
"""

import json
import os
from datetime import datetime
from urllib.parse import quote

from flask import Flask, redirect, request, url_for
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

    from app import content

    manifest_path = os.path.join(app.static_folder, "img", "web", "manifest.json")
    with open(manifest_path, encoding="utf-8") as fh:
        image_manifest = json.load(fh)

    # Changes whenever the CSS or JS changes, so browsers fetch the new files.
    assets = [os.path.join(app.static_folder, "src", "css", "output.css"),
              os.path.join(app.static_folder, "js", "site.js")]
    asset_version = str(max([int(os.path.getmtime(f)) for f in assets if os.path.exists(f)], default=1))
    if app.config.get("SEND_FILE_MAX_AGE_DEFAULT") is None:
        app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7

    @app.template_filter("fmt_date")
    def fmt_date(value):
        """2026-12-15 -> 15 December 2026"""
        d = datetime.strptime(value, "%Y-%m-%d")
        return f"{d.day} {d:%B %Y}"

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
            "content": content,
            "img_meta": image_manifest,
            "canonical_url": app.config["SITE_URL"].rstrip("/") + request.path,
            "whatsapp_url": whatsapp_url,
            "img_url": img_url,
            "service_href": service_href,
            "asset_version": asset_version,
        }

    def service_href(s):
        """Service page, or the quote form for services without a page."""
        if s.get("page", True):
            return url_for("main.service_detail", slug=s["slug"])
        return url_for("main.contact_us", service=s["key"]) + "#quote"

    def img_url(key, size="max", external=False):
        """URL of a processed photo: "max" = full resolution, "mid" = up to 1280px."""
        widths = image_manifest[key]["widths"]
        w = widths[-1] if size == "max" else max([x for x in widths if x <= 1280] or widths[:1])
        return url_for("static", filename=f"img/web/{key}-{w}.webp", _external=external)

    def whatsapp_url(topic="your services"):
        # Page topics arrive as escaped HTML (Markup); turn them back into plain
        # text so "I'd" and "&" are not sent to WhatsApp as "&#39;" and "&amp;".
        if hasattr(topic, "unescape"):
            topic = topic.unescape()
        text = str(content.WHATSAPP_GREETING) + str(topic) + "."
        return f"https://wa.me/{content.WHATSAPP_NUMBER}?text={quote(text)}"

    @app.before_request
    def enforce_canonical_host():
        """Serve every page from one host (e.g. www.jmf.co.ke) to avoid duplicates."""
        host = app.config.get("CANONICAL_HOST")
        if host and request.host != host and not request.host.startswith(("127.0.0.1", "localhost")):
            target = app.config["SITE_URL"].rstrip("/") + request.full_path.rstrip("?")
            return redirect(target, code=301)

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
