#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Public site pages, quote form handling and crawler files.
"""

import os
from datetime import date, datetime

from flask import (
    Response,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)

from app import db

from .. import content, login_manager
from ..emails import send_email
from ..models import Contact
from . import main_bp
from .forms import ContactForm


@login_manager.user_loader
def load_user(user_id):
    return None


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/services")
def services():
    return render_template("services.html")


@main_bp.route("/services/<slug>")
def service_detail(slug):
    if slug == "graphic-design-nairobi":  # old page; design is now listed on /services
        return redirect(url_for("main.services"), 301)
    service = content.SERVICES_BY_SLUG.get(slug) or abort(404)
    studies = [c for c in content.CASE_STUDIES if slug in c["service_slugs"]]
    posts = [p for p in content.BLOG_POSTS if p["service"] == slug]
    return render_template("service.html", service=service, studies=studies, posts=posts)


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")


@main_bp.route("/work/<slug>")
def case_study(slug):
    if slug in content.RETIRED_CASE_STUDIES:
        return redirect(url_for("main.portfolio"), 301)
    study = content.CASE_STUDIES_BY_SLUG.get(slug) or abort(404)
    others = [c for c in content.CASE_STUDIES if c["slug"] != slug]
    return render_template("case_study.html", study=study, others=others)


@main_bp.route("/blog")
def blog():
    return render_template("blog_index.html")


@main_bp.route("/blog/<slug>")
def blog_post(slug):
    post = content.BLOG_BY_SLUG.get(slug) or abort(404)
    others = [p for p in content.BLOG_POSTS if p["slug"] != slug]
    service = content.SERVICES_BY_SLUG.get(post["service"])
    return render_template("blog_post.html", post=post, others=others, service=service)


@main_bp.route("/contact_us", methods=["GET", "POST"])
def contact_us():
    form = ContactForm()
    if request.method == "GET":
        wanted = request.args.get("service", "")
        service = content.SERVICES_BY_SLUG.get(wanted)
        valid_keys = {key for key, _ in content.SERVICE_CHOICES}
        form.service_type.data = service["key"] if service else (wanted if wanted in valid_keys else "")
        package = request.args.get("package", "").strip()[:40]
        if service and package:
            form.message.data = f"I'm interested in the {service['name']} {package} package."

    if form.validate_on_submit():
        first, _, last = form.name.data.strip().partition(" ")
        try:
            contact = Contact(
                first_name=first[:50],
                last_name=last.strip()[:50],
                email=form.email.data.strip(),
                phone_number=form.clean_phone()[:15],
                service_type=form.service_type.data,
                project_date=form.project_date.data.isoformat() if form.project_date.data else None,
                message=(form.message.data or "").strip(),
            )
            db.session.add(contact)
            db.session.commit()
        except Exception:
            db.session.rollback()
            current_app.logger.exception("Could not save quote request")
            flash("Sorry, we couldn't send your request. Please try again or message us on WhatsApp.", "error")
            return redirect(url_for("main.contact_us"))

        # Emails are best effort: the request is already saved.
        try:
            send_email(
                to=current_app.config["SALES_TEAM_EMAILS"],
                subject="New quote request",
                template="emails/contact_notification",
                contact=contact,
                current_year=datetime.now().year,
            )
            send_email(
                to=contact.email,
                subject="Thank you for contacting JMF Media",
                template="emails/contact_confirmation",
                user_name=form.name.data.strip(),
                current_year=datetime.now().year,
            )
        except Exception:
            current_app.logger.exception("Quote request saved but email failed")

        flash(f"Thanks, {first}! Your request is in. {content.REPLY_PROMISE}", "success")
        return redirect(url_for("main.contact_us"))

    return render_template("contact_us.html", form=form)


# --------------------------------------------------------------------------
# Old and alternative URLs: one permanent home for each page
# --------------------------------------------------------------------------


@main_bp.route("/get_a_quote")
@main_bp.route("/get-a-quote")
@main_bp.route("/contact-us")
@main_bp.route("/contact")
def contact_aliases():
    return redirect(url_for("main.contact_us", **request.args), code=301)


# --------------------------------------------------------------------------
# Crawler files
# --------------------------------------------------------------------------


def _static_text(filename, mimetype):
    return send_from_directory(
        os.path.join(current_app.root_path, "static"), filename, mimetype=mimetype
    )


@main_bp.route("/robots.txt")
def robots():
    return _static_text("robots.txt", "text/plain")


@main_bp.route("/humans.txt")
def humans():
    return _static_text("humans.txt", "text/plain")


@main_bp.route("/llms.txt")
def llms():
    return _static_text("llms.txt", "text/plain")


@main_bp.route("/sitemap.xml")
def sitemap():
    """Sitemap built from the live routes, so every URL in it exists."""
    base = current_app.config["SITE_URL"].rstrip("/")
    today = date.today().isoformat()
    pages = [
        (url_for("main.index"), "1.0", "weekly", today),
        (url_for("main.services"), "0.9", "monthly", today),
        (url_for("main.portfolio"), "0.9", "weekly", today),
        (url_for("main.about"), "0.7", "monthly", today),
        (url_for("main.contact_us"), "0.8", "monthly", today),
        (url_for("main.blog"), "0.7", "weekly", today),
    ]
    pages += [(url_for("main.service_detail", slug=s["slug"]), "0.9", "monthly", today) for s in content.PAGE_SERVICES]
    pages += [(url_for("main.case_study", slug=c["slug"]), "0.7", "monthly", today) for c in content.CASE_STUDIES]
    pages += [(url_for("main.blog_post", slug=p["slug"]), "0.6", "yearly", p["date"]) for p in content.BLOG_POSTS]

    xml = render_template("sitemap.xml", base=base, pages=pages)
    return Response(xml, mimetype="application/xml")
