import pydantic
import typing
import datetime

from models.enums import NotificationStatusEnum


# TODO: исправить импорты
# TODO: вынести бизнес логику из роутеров
# TODO: валидацию id в модели pydantic
class EmailNotificationRequest(pydantic.BaseModel):
    id: typing.Optional[str] = None
    recipient_email: pydantic.EmailStr
    template_id: str
    variables: dict[str, str] = {}


class EmailTemplate(pydantic.BaseModel):
    id: str
    name: str
    subject: str
    html_body: str
    created_at: datetime.datetime
    updated_at: typing.Optional[datetime.datetime] = None


class NotificationStatus(pydantic.BaseModel):
    id: str
    request_id: str
    status: NotificationStatusEnum
    message: typing.Optional[str] = None
    sent_at: typing.Optional[datetime.datetime] = None
