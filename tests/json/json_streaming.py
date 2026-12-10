import json
from typing import Any, Generator

import pytest


def test_read_events():
    def read_events(path: str) -> Generator[dict, Any, None]:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    event = json.loads(line)
                    if isinstance(event, dict):
                        yield event
                except json.JSONDecodeError:
                    continue

    result = list(read_events("tests/json/events.jsonl"))

    expected = [
        {'duration': 120, 'type': 'login', 'user': 'alice'},
        {'duration': 50, 'type': 'click', 'user': 'bob'},
        {'duration': 80, 'type': 'click', 'user': 'alice'},
        {'duration': 200, 'type': 'login', 'user': 'bob'},
        {'duration': 150, 'type': 'click', 'user': 'charlie'}
    ]
    assert result == expected


def test_filter_events():
    def filter_events(events, min_duration: int):
        return [event for event in json.loads(events) if event.get("duration", -1) >= min_duration]

    input_events = """[
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "charlie", "type": "click", "duration": 150}
    ]"""
    result = list(filter_events(input_events, 120))
    expected = [
        {'duration': 120, 'type': 'login', 'user': 'alice'},
        {'duration': 200, 'type': 'login', 'user': 'bob'},
        {'duration': 150, 'type': 'click', 'user': 'charlie'}
    ]
    assert result == expected


def test_aggregate_by_user():
    def aggregate_by_user(events):
        """Return {user: (count, total_duration)}."""
        agg_result = {}
        events_obj = json.loads(events)
        for event in events_obj:
            if "user" not in event or "duration" not in event:
                continue
            event_user = event["user"]
            existed = agg_result.get(event_user, (0, 0))
            agg_result[event_user] = (existed[0] + 1, existed[1] + event["duration"])
        return agg_result

    input_events = """[
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "charlie", "type": "click", "duration": 150}
    ]"""
    result = aggregate_by_user(input_events)

    expected = {'alice': (2, 200), 'bob': (2, 250), 'charlie': (1, 150)}
    assert result == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
