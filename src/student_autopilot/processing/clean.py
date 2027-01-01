"""Clean, de-duplicate, sort and filter assignments."""

from datetime import datetime, timezone

from ..models import Assignment


def parse(raw: dict) -> Assignment:
    due = raw.get("due")
    return Assignment(
        id=str(raw["id"]),
        title=" ".join(raw["title"].split()),
        course=" ".join(raw["course"].split()),
        due_at=datetime.fromtimestamp(due, tz=timezone.utc) if due is not None else None,
        url=raw["url"],
    )


def process(raw_records: list[dict]) -> list[Assignment]:
    """Parse records, keep the last copy of each id, and sort by due date (undated last)."""
    unique = {a.id: a for a in map(parse, raw_records)}
    latest = datetime.max.replace(tzinfo=timezone.utc)
    return sorted(unique.values(), key=lambda a: a.due_at or latest)


def upcoming(assignments: list[Assignment], now: datetime) -> list[Assignment]:
    """Drop assignments whose due date has passed. Undated ones are kept."""
    return [a for a in assignments if a.due_at is None or a.due_at >= now]
