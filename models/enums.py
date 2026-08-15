import enum


class NotificationStatusEnum(str, enum.Enum):
    pending = "pending"
    sent = "sent"
    failed = "failed"
