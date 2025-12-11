import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Event.settings')
django.setup()

from django.test import Client
from django.urls import reverse

def verify_pages():
    client = Client()
    pages = [
        ('index', {}),
        ('login', {}),
        ('register_student', {}),
        ('register_teacher', {}),
        ('register_parent', {}),
        ('browse', {}),
        ('student_feedback', {}),
        ('createevent', {}),
        ('venue_allocation', {}),
        ('admin_manage', {}),
    ]

    print("Verifying public pages...")
    for name, args in pages:
        try:
            url = reverse(name, kwargs=args)
            response = client.get(url)
            if response.status_code == 200:
                print(f"[OK] {name}")
            else:
                print(f"[FAIL] {name}: Status {response.status_code}")
        except Exception as e:
            print(f"[ERROR] {name}: {e}")

    print("\nVerifying dashboard access (expecting redirects for anon users)...")
    dashboards = [
        ('student_dashboard', {}),
        ('teacher_dashboard', {}),
        ('admin_dashboard', {}),
        ('parent_dashboard', {}),
    ]

    for name, args in dashboards:
        try:
            url = reverse(name, kwargs=args)
            response = client.get(url)
            # Should redirect to login (302) because of @login_required (if applied) or crash if logic assumes user.attribute
            # Let's see what happens.
            if response.status_code == 302:
                print(f"[OK-REDIRECT] {name} redirected as expected (Login required)")
            elif response.status_code == 200:
                print(f"[OK-OPEN] {name} is accessible (might need @login_required)")
            else:
                print(f"[STATUS {response.status_code}] {name}")
        except Exception as e:
            print(f"[ERROR] {name}: {e}")

if __name__ == "__main__":
    verify_pages()
