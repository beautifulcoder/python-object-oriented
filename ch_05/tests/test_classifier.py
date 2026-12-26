"""
Python 3 Object-Oriented Programming Case Study

Chapter 5, When to Use Object-Oriented Programming
"""
import base64
import csv
from pathlib import Path
from pytest import *
import classifier
from werkzeug.security import generate_password_hash

NORIKO_PASSWORD = generate_password_hash("Hunter2")
EMMA_PASSWORD = generate_password_hash("example")


@fixture(scope="module")
def app_client():
    test_users = [
        classifier.User(
                username='noriko',
                email='noriko@example.com',
                real_name='Noriko K. L.',
                role=classifier.Role.BOTANIST,
                password=NORIKO_PASSWORD
            ),
        classifier.User(
            username='emma',
            email='emma@example.com',
            real_name='Emma K.',
            role=classifier.Role.RESEARCHER,
            password=EMMA_PASSWORD
        )
    ]
    with classifier.app.app_context():
        classifier.app.config['TESTING'] = True
        classifier.app.config['USER_FILE'] = Path.cwd()/"test_data"
        for u in test_users:
            classifier.users.add_user(u)

    yield classifier.app.test_client()


def test_health_check(app_client):
    result = app_client.get("health")
    assert result.status_code == 200
    assert result.json == {
        "status": "OK",
        "user_count": 2,
        "users": [
            {
                'email': 'noriko@example.com',
                'role': 'botanist',
                'password': NORIKO_PASSWORD,
                'real_name': 'Noriko K. L.',
                'username': 'noriko'
             },
            {
                'email': 'emma@example.com',
                'role': 'researcher',
                'password': EMMA_PASSWORD,
                'real_name': 'Emma K.',
                'username': 'emma'

            },
        ]
    }


def test_whoami_good(app_client):
    credentials = base64.b64encode("noriko:Hunter2".encode("utf-8"))
    result = app_client.get(
        "whoami",
        headers={
            "Authorization": f"BASIC {credentials.decode('ASCII')}"
        }
    )
    assert result.status_code == 200
    print(result.json)
    assert result.json["status"] == "OK"


def test_whoami_bad(app_client):
    credentials = base64.b64encode("noriko:not my passowrd".encode("utf-8"))
    result = app_client.get(
        "whoami",
        headers={
            "Authorization": f"BASIC {credentials.decode('ASCII')}"
        }
    )
    assert result.status_code == 401
    print(result.json)
    assert result.json["message"] == "Unknown User"
