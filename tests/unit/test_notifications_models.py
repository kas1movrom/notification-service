import pytest
from models import EmailNotificationRequest

def test_valid_email_notification_request():
    data = {
        "recipient_email": "user@example.com",
        "template_id": "profile_created",
        "variables": {"name": "Roman"}
    }
    req = EmailNotificationRequest(**data)
    assert req.recipient_email == "user@example.com"
    assert req.template_id == "profile_created"

def test_invalid_email_raises_error():
    with pytest.raises(ValueError):
        EmailNotificationRequest(
            recipient_email="not-an-email",
            template_id="test",
            variables={}
        )

def test_template_id_as_string():
    req = EmailNotificationRequest(
        recipient_email="a@b.com",
        template_id="123",
        variables={}
    )
    assert req.template_id == "123"