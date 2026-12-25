import pytest

class Transaction:
    def __init__(self, database):
        self.database = database

    def __enter__(self):
        self.independent_copy = self.database.copy()
        return self.independent_copy

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.database.update(self.independent_copy)

database = {"balance": 100}

with Transaction(database) as data:
    data["balance"] -= 30

def test_transaction_success():
    database = {"balance": 100}

    with Transaction(database) as data:
        data["balance"] -= 30
        assert data["balance"] == 70

    assert database["balance"] == 70

def test_transaction_original_balance_after_exception():
    database = {"balance": 100}
    with pytest.raises(ValueError):
        with Transaction(database) as data:
            data["balance"] -= 30
            assert data["balance"] == 70
            raise ValueError

    assert database["balance"] == 100

def test_transaction_independent_copy():
    database = {"balance": 100}

    with Transaction(database) as data:
        data["balance"] -= 30
        assert data["balance"] == 70
        assert database["balance"] == 100


