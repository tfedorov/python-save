from typing import Any

import pytest


def test_filter_events():
    input_events: list[dict[str, str | int]] = [
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "alice", "type": "logout", "duration": 30},
        {"user": "charlie", "type": "click", "duration": 150},
        {"user": "charlie", "duration": 150},  # extra one for checking
    ]

    def filter_events(events: list[dict[str, str | int]], event_type):
        return [filtered for filtered in events if "type" in filtered.keys() and filtered["type"] == event_type]

    result = filter_events(input_events, "click")
    expected = [
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "charlie", "type": "click", "duration": 150},
    ]
    assert result == expected


def test_count_by_user():
    input_events: list[dict[str, str | int]] = [
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "alice", "type": "logout", "duration": 30},
        {"user": "charlie", "type": "click", "duration": 150},
        {"type": "click", "duration": 150},  # extra one for checking
    ]

    def count_by_user(events):
        users_event = {}
        for event in events:
            if "user" in event.keys():
                user: str = event["user"]
                count_user: int = users_event.get(user, 0)
                users_event[user] = count_user + 1
        return users_event

    result = count_by_user(input_events)
    expected = {"alice": 3, "bob": 2, "charlie": 1}
    assert result == expected


def test_average_duration_by_type():
    input_events: list[dict[str, str | int]] = [
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "alice", "type": "logout", "duration": 30},
        {"user": "charlie", "type": "click", "duration": 150},
        {"type": "click", "duration": 150},  # extra one for checking
    ]

    def average_duration_by_type(events):
        users_event = {}
        for event in events:
            if "type" in event.keys() and "duration" in event.keys():
                user: str = event["type"]
                dur_count = users_event.get(user, (0, 0))
                user_duration: str = event["duration"]
                users_event[user] = (dur_count[0] + user_duration, dur_count[1] + 1)
                users_duration = {}

        for key, value in users_event.items():
            users_duration.update({key: (value[0] / value[1])})
        return users_duration

    result = average_duration_by_type(input_events)
    expected = {'click': 107.5, 'login': 160.0, 'logout': 30.0}
    assert result == expected


def test_top_users():
    input_events: list[dict[str, str | int]] = [
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "alice", "type": "logout", "duration": 30},
        {"user": "charlie", "type": "click", "duration": 150},
        {"type": "click", "duration": 150},  # extra one for checking
    ]

    def top_users(events, n):
        users_event = {}
        for event in events:
            if "user" in event.keys():
                user: str = event["user"]
                count_user: int = users_event.get(user, 0)
                users_event[user] = count_user + 1

        sorted_dict = sorted(users_event.items(), key=lambda x: (- x[1], x[0]))
        return [top[0] for top in sorted_dict[:n]]

    result = top_users(input_events, 2)
    expected = ['alice', 'bob']
    assert result == expected


def test_events_stream():
    input_events: list[dict[str, str | int]] = [
        {"user": "alice", "type": "login", "duration": 120},
        {"user": "bob", "type": "click", "duration": 50},
        {"user": "alice", "type": "click", "duration": 80},
        {"user": "bob", "type": "login", "duration": 200},
        {"user": "alice", "type": "logout", "duration": 30},
        {"user": "charlie", "type": "click", "duration": 150},
        {"user": "charlie", "type": "click"},  # extra one for checking
    ]

    def events_stream(events, min_duration):
        for event in events:
            if "duration" in event.keys() and event["duration"] >= min_duration:
                yield event

    result = events_stream(input_events, 120)
    assert next(result) == {'duration': 120, 'type': 'login', 'user': 'alice'}
    assert next(result) == {"user": "bob", "type": "login", "duration": 200}
    assert next(result) == {"user": "charlie", "type": "click", "duration": 150}


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
