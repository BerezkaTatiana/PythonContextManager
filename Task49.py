import asyncio
import pytest

class AsyncConnection:

    def __init__(self):
        self.connected = False

    async def __aenter__(self):
        await asyncio.sleep(3)
        self.connected = True
        print("Connected")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.connected = False
        print("Disconnected")

    async def send(self, message):
        if not self.connected:
            raise RuntimeError("There is no connection")

        print(f"Message sent: {message}")

async def main():
    async with AsyncConnection() as connection:
        await connection.send("Hello")

asyncio.run(main())

@pytest.mark.asyncio
async def test_test_connection_established():
    async with AsyncConnection() as connection:
        assert connection.connected is True

@pytest.mark.asyncio
async def test_connection_closed():
    connection = AsyncConnection()

    async with connection:
        assert connection.connected is True

    assert connection.connected is False

@pytest.mark.asyncio
async def test_send_without_connection():
    connection = AsyncConnection()

    with pytest.raises(RuntimeError):
        await connection.send("Hello")

@pytest.mark.asyncio
async def test_connection_closed_after_exception():
    connection = AsyncConnection()

    with pytest.raises(ValueError):
        async with connection:
            raise ValueError("Something went wrong")

    assert connection.connected is False