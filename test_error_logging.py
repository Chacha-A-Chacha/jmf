#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
# SPDX-License-Identifier: MIT
# Designed and developed by Chacha Technologies - https://chacha.ke

"""
Test script for JMF Media error logging system
Tests error email template rendering and functionality
"""

import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from flask import Flask

from app import create_app, mail


def test_error_template_rendering():
    """Test that error email templates can be rendered correctly"""
    print("=" * 80)
    print("TESTING ERROR EMAIL TEMPLATE RENDERING")
    print("=" * 80)

    app = create_app("development")

    with app.app_context():
        from flask import render_template

        # Sample error data
        error_data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC"),
            "severity": "ERROR",
            "error_type": "ZeroDivisionError",
            "error_message": "division by zero",
            "traceback": """Traceback (most recent call last):
  File "/app/main/routes.py", line 180, in test_error
    result = 1 / 0
ZeroDivisionError: division by zero""",
            "environment": "DEVELOPMENT",
            "error_id": "1699876543.123-12345",
            "request_info": {
                "url": "http://localhost:5000/test_error",
                "method": "GET",
                "remote_addr": "127.0.0.1",
                "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "referrer": "http://localhost:5000/",
            },
        }

        try:
            # Test HTML template
            print("\n1. Testing HTML template rendering...")
            html_content = render_template("emails/error_log.html", **error_data)
            print("   ✓ HTML template rendered successfully")
            print(f"   Length: {len(html_content)} characters")

            # Test TEXT template
            print("\n2. Testing TEXT template rendering...")
            text_content = render_template("emails/error_log.txt", **error_data)
            print("   ✓ TEXT template rendered successfully")
            print(f"   Length: {len(text_content)} characters")

            # Save samples to files for inspection
            print("\n3. Saving sample outputs...")

            with open("sample_error_email.html", "w", encoding="utf-8") as f:
                f.write(html_content)
            print("   ✓ Saved HTML sample to: sample_error_email.html")

            with open("sample_error_email.txt", "w", encoding="utf-8") as f:
                f.write(text_content)
            print("   ✓ Saved TEXT sample to: sample_error_email.txt")

            print("\n" + "=" * 80)
            print("✓ ALL TEMPLATE TESTS PASSED")
            print("=" * 80)

            print("\nYou can now open the sample files to preview the error emails:")
            print("  - sample_error_email.html (open in browser)")
            print("  - sample_error_email.txt (open in text editor)")

            return True

        except Exception as e:
            print(f"\n✗ ERROR: {str(e)}")
            import traceback

            traceback.print_exc()
            return False


def test_error_handler_setup():
    """Test that error handler is properly configured"""
    print("\n" + "=" * 80)
    print("TESTING ERROR HANDLER CONFIGURATION")
    print("=" * 80)

    app = create_app("production")  # Use production config

    with app.app_context():
        print(f"\n1. Application created in '{app.config['ENV']}' mode")
        print(f"   Debug: {app.debug}")
        print(f"   Testing: {app.testing}")

        # Check if error handler is registered
        print("\n2. Checking registered log handlers...")
        handlers = app.logger.handlers
        print(f"   Found {len(handlers)} handler(s)")

        for i, handler in enumerate(handlers, 1):
            print(f"   {i}. {handler.__class__.__name__}")

        # Check for TemplatedSMTPHandler
        from app.error_handler import TemplatedSMTPHandler

        smtp_handlers = [h for h in handlers if isinstance(h, TemplatedSMTPHandler)]

        if smtp_handlers:
            print(f"\n   ✓ Found {len(smtp_handlers)} TemplatedSMTPHandler(s)")
        else:
            print("\n   ℹ No TemplatedSMTPHandler found (expected in DEBUG mode)")

        print("\n3. Mail configuration:")
        print(f"   MAIL_SERVER: {app.config.get('MAIL_SERVER', 'Not set')}")
        print(f"   MAIL_PORT: {app.config.get('MAIL_PORT', 'Not set')}")
        print(f"   SALES_TEAM_EMAILS: {app.config.get('SALES_TEAM_EMAILS', 'Not set')}")

        print("\n" + "=" * 80)
        print("✓ ERROR HANDLER CONFIGURATION CHECK COMPLETE")
        print("=" * 80)

        return True


def test_manual_error_logging():
    """Test manually logging an error"""
    print("\n" + "=" * 80)
    print("TESTING MANUAL ERROR LOGGING")
    print("=" * 80)

    app = create_app("development")

    with app.app_context():
        print("\n1. Logging a test error...")

        try:
            # This will create an error
            result = 1 / 0
        except Exception as e:
            app.logger.error(f"Test error: {str(e)}", exc_info=True)
            print("   ✓ Error logged successfully")
            print(f"   Error type: {type(e).__name__}")
            print(f"   Error message: {str(e)}")

        print("\n" + "=" * 80)
        print("✓ MANUAL ERROR LOGGING TEST COMPLETE")
        print("=" * 80)
        print(
            "\nNote: Email will only be sent in production mode with valid mail config"
        )

        return True


def main():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("JMF MEDIA - ERROR LOGGING SYSTEM TEST SUITE")
    print("=" * 80)

    tests = [
        ("Template Rendering", test_error_template_rendering),
        ("Error Handler Setup", test_error_handler_setup),
        ("Manual Error Logging", test_manual_error_logging),
    ]

    results = []

    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ Test '{test_name}' failed with exception: {str(e)}")
            import traceback

            traceback.print_exc()
            results.append((test_name, False))

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {test_name}")

    passed = sum(1 for _, result in results if result)
    total = len(results)

    print(f"\nResults: {passed}/{total} tests passed")

    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
        return 0
    else:
        print(f"\n✗ {total - passed} TEST(S) FAILED")
        return 1


if __name__ == "__main__":
    sys.exit(main())
