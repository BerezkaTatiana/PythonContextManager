from contextlib import contextmanager
import pytest

@contextmanager
def temporary_user(database, id, name):
    if id in database:
        raise ValueError("The user is already exist")
    database[id] = name

    try:
        yield name
    finally:
        database.pop(id)

database = {}
with temporary_user(database, 123, "Alex") as user:
    print(user)

def test_temporary_user_adding():
    database = {}
    with temporary_user(database, 123, "Alex"):
        assert database[123] == "Alex"

def test_temporary_user_restore_database():
    database = {}
    with temporary_user(database, 123, "Alex"):
        assert database[123] == "Alex"

    assert 123 not in database

def test_temporary_user_raise_error():
    database = {123: "John"}
    with pytest.raises(ValueError):
        with temporary_user(database, 123, "Alex"):
            pass

    assert database == {123: "John"}

def test_temporary_user_remove_after_exception():
    database = {}

    with pytest.raises(ValueError):
        with temporary_user(database, 123, "Alex"):
            raise ValueError("Something went wrong")

    assert 123 not in database