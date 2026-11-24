import pytest


def test_pop():
    input_dict = {"a": 1, "b": 2}

    result = input_dict.pop("a")

    assert result == 1
    expected = {"b": 2}
    assert input_dict == expected


def test_update():
    input_dict = {"name": "Jarvis", "version": 1.0}
    new_data = {"version": 2.0, "role": "assistant"}

    input_dict.update(new_data)

    expected = {'name': 'Jarvis', 'version': 2.0, 'role': 'assistant'}
    assert input_dict == expected


def test_items():
    input_dict = {"name": "Jarvis", "version": 1.0}

    result_items = [item[0] + ": " + str(item[1]) for item in input_dict.items()]

    expected = ['name: Jarvis', 'version: 1.0']
    assert result_items == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
