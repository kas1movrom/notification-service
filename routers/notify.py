from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import fastapi
import models
from models.enums import NotificationStatusEnum
from config import settings
from storage import notifications_db, templates_db
import uuid
from datetime import datetime
from services.cache import cache_service
import json
from exceptions import http_not_found
from logger import get_logger

router = fastapi.APIRouter(prefix="/notify", tags=["notifications"])
logger = get_logger(__name__)

# TODO: вынести логику бэкграунд такси куда-либо
def send_email_task(request: models.EmailNotificationRequest, notification_id: str):
    try:
        template = cache_service.get(f"{request.template_id}")
        if not template:
            template = templates_db[request.template_id]

            data = {"html_body": template.html_body, "subject": template.subject}
            cache_service.set(
                key=f"{request.template_id}", value=json.dumps(data), ttl=60
            )
        else:
            data = json.loads(template)

        body = data["html_body"]
        for key, value in request.variables.items():
            body = body.replace(f"{key}", f"{value}")

        body = body.replace("{{ ", "").replace(" }}", "")

        msg = MIMEMultipart()
        msg["Subject"] = data["subject"]
        msg["From"] = settings.from_email
        msg["To"] = request.recipient_email
        msg.attach(MIMEText(body, "html"))

        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            server.starttls()
            server.login(settings.smtp_user, settings.smtp_password)
            server.send_message(msg)

        notification = notifications_db[notification_id]
        notification.status = NotificationStatusEnum.sent
        notification.sent_at = datetime.now()
        notification.message = "Email sent successfully"

    except Exception as e:
        notification = notifications_db[notification_id]
        notification.status = NotificationStatusEnum.failed
        notification.message = str(e)


@router.post("/email", response_model=models.NotificationStatus)
def send_email(
    request: models.EmailNotificationRequest, background_tasks: fastapi.BackgroundTasks
):
    req_id = request.id or str(uuid.uuid4())
    notification_id = str(uuid.uuid4())

    if request.template_id not in templates_db:
        logger.warning("Template not found", extra={
            "request_id": req_id,
            "template_id": request.template_id
        })
        raise http_not_found(f"Template {request.template_id} not found")

    status = models.NotificationStatus(
        id=notification_id,
        request_id=req_id,
        status=NotificationStatusEnum.pending,
        message="Notification is pending",
        sent_at=None,
    )

    notifications_db[notification_id] = status

    background_tasks.add_task(send_email_task, request, notification_id)

    return status


@router.get("/status/{notification_id}", response_model=models.NotificationStatus)
def get_status(notification_id: str):
    if notification_id not in notifications_db:
        logger.warning("Notification not found", extra={
            "notification_id": notification_id
        })
        raise http_not_found(f"Notification {notification_id} not found")

    return notifications_db[notification_id]
