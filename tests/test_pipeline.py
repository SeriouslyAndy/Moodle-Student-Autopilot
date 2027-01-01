from datetime import datetime, timezone
from pathlib import Path

from student_autopilot import storage
from student_autopilot.bot.client import format_deadlines
from student_autopilot.processing.clean import process, upcoming

SAMPLE = Path(__file__).parent.parent / "samples" / "raw_assignments.json"


def sample_assignments():
    return process(storage.read_json(SAMPLE))


def test_process_cleans_deduplicates_and_sorts():
    result = sample_assignments()
    assert [a.id for a in result] == ["101", "102", "103"]
    assert result[1].title == "Lab report 2"


def test_upcoming_drops_past_and_keeps_undated():
    now = datetime.fromtimestamp(4070950000, tz=timezone.utc)
    assert [a.id for a in upcoming(sample_assignments(), now)] == ["102", "103"]


def test_storage_round_trip(tmp_path):
    path = tmp_path / "data" / "assignments.json"
    storage.save_assignments(path, sample_assignments())
    assert storage.load_assignments(path) == sample_assignments()


def test_format_deadlines():
    text = format_deadlines(sample_assignments())
    assert "**Project proposal** (Systems Engineering): <t:4070908800:R>" in text
    assert "no due date" in text
    assert format_deadlines([]) == "No upcoming deadlines."
    assert len(format_deadlines(sample_assignments() * 50)) < 2000
