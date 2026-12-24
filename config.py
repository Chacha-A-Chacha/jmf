#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Configuration classes. All settings and credentials come from the environment (see .env.example).
"""

import os

from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))

# Settings and credentials come from the environment. A local .env file is
# loaded if present; variables already set on the server take precedence.
# See .env.example for the full list.
load_dotenv(os.path.join(basedir, ".env"))


def _email_list(value):
    """Split a comma-separated list of addresses from an env variable."""
    return [addr.strip() for addr in (value or "").split(",") if addr.strip()]


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")

    MAIL_SERVER = os.environ.get("MAIL_SERVER")
    MAIL_PORT = int(os.environ.get("MAIL_PORT") or "465")
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "false").lower()
    MAIL_USE_SSL = os.environ.get("MAIL_USE_SSL", "true").lower()
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")

    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_DEFAULT_SENDER") or MAIL_USERNAME
    MAIL_SUBJECT_PREFIX = os.environ.get("MAIL_SUBJECT_PREFIX", "JMF Media")
    MAIL_SENDER = os.environ.get("MAIL_SENDER") or MAIL_DEFAULT_SENDER
    ADMIN = os.environ.get("ADMIN")

    SALES_TEAM_EMAILS = _email_list(os.environ.get("SALES_TEAM_EMAILS"))

    SSL_REDIRECT = False

    # Public address of the site, used for canonical links and the sitemap.
    SITE_URL = os.environ.get("SITE_URL", "https://www.jmf.co.ke")
    # When set (e.g. www.jmf.co.ke), requests for any other host, such as
    # jmf.co.ke, are sent there with a 301 so Google sees one copy of each page.
    CANONICAL_HOST = os.environ.get("CANONICAL_HOST", "")

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_RECORD_QUERIES = True

    @staticmethod
    def init_app(app):
        pass


class DevelopmentConfig(Config):
    DEBUG = True
    # Throwaway key for local runs only; sessions reset on restart.
    SECRET_KEY = Config.SECRET_KEY or os.urandom(32).hex()
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(basedir, "data-dev.sqlite")


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = Config.SECRET_KEY or "testing-only-key"
    SQLALCHEMY_DATABASE_URI = os.environ.get("TEST_DATABASE_URL") or "sqlite://"
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL"
    ) or "sqlite:///" + os.path.join(basedir, "data.sqlite")

    @classmethod
    def init_app(cls, app):
        Config.init_app(app)

        if not app.config.get("SECRET_KEY"):
            raise RuntimeError("SECRET_KEY must be set in the environment or .env")

        # email errors to the administrators using custom template handler
        # The actual setup is done in create_app() after mail is initialized
        # This ensures we have access to Flask-Mail for template-based error emails
        pass


class HerokuConfig(ProductionConfig):
    SSL_REDIRECT = True if os.environ.get("DYNO") else False

    @classmethod
    def init_app(cls, app):
        ProductionConfig.init_app(app)

        # handle reverse proxy server headers
        try:
            from werkzeug.middleware.proxy_fix import ProxyFix
        except ImportError:
            from werkzeug.contrib.fixers import ProxyFix
        app.wsgi_app = ProxyFix(app.wsgi_app)

        # log to stderr
        import logging
        from logging import StreamHandler

        file_handler = StreamHandler()
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)


class DockerConfig(ProductionConfig):
    @classmethod
    def init_app(cls, app):
        ProductionConfig.init_app(app)

        # log to stderr
        import logging
        from logging import StreamHandler

        file_handler = StreamHandler()
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)


class UnixConfig(ProductionConfig):
    @classmethod
    def init_app(cls, app):
        ProductionConfig.init_app(app)

        # log to syslog
        import logging
        from logging.handlers import SysLogHandler

        syslog_handler = SysLogHandler()
        syslog_handler.setLevel(logging.INFO)
        app.logger.addHandler(syslog_handler)


config = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "heroku": HerokuConfig,
    "docker": DockerConfig,
    "unix": UnixConfig,
    "default": DevelopmentConfig,
}
