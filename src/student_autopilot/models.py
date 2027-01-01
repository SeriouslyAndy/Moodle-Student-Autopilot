"""The data shared between processing and the bot."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Assignment:
    id: str
    title: str
    course: str
    due_at: datetime | None  # UTC; None when Moodle shows no due date
    url: str
