"""JSON files that connect the stages."""

import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from .models import Assignment


def write_json(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")


def read_json(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_assignments(path: Path, assignments: list[Assignment]) -> None:
    write_json(
        path,
        [
            {**asdict(a), "due_at": a.due_at.isoformat() if a.due_at else None}
            for a in assignments
        ],
    )


def load_assignments(path: Path) -> list[Assignment]:
    return [
        Assignment(
            **{**r, "due_at": datetime.fromisoformat(r["due_at"]) if r["due_at"] else None}
        )
        for r in read_json(path)
    ]
