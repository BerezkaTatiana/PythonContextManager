from contextlib import AsyncExitStack
from Task49 import AsyncConnection
import asyncio
import pytest

class MultiConnectionManager:

    def __init__(self, count):
        self.count = count
        self.stack = None

    async def __aenter__(self):
        self.stack = AsyncExitStack()
        connections = []

        try:
            for _ in range(self.count):
                connection = await self.stack.enter_async_context(
                    AsyncConnection()
                )
                connections.append(connection)
            return connections

        except BaseException:
            await self.stack.aclose()
            raise

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.stack.__aexit__(
            exc_type, exc_val, exc_tb
        )

async def main():
    async with MultiConnectionManager(3) as connections:

        print(f"Active connections: {len(connections)}")

        for connection in connections:
            print(connection.connected)

asyncio.run(main())

@pytest.mark.asyncio
async def test_multiple_connections_success():
    async with MultiConnectionManager(3) as connections:
        assert len(connections) == 3

        for connection in connections:
            assert connection.connected

    for connection in connections:
        assert not connection.connected

@pytest.mark.asyncio
async def test_multiple_connections_block_exception():
    with pytest.raises(ValueError):
        async with MultiConnectionManager(3) as connections:
            raise ValueError("Test error")

    for connection in connections:
        assert not connection.connected

@pytest.mark.asyncio
async def test_multiple_connections_setup_exception(monkeypatch):
    original_enter = AsyncConnection.__aenter__
    counter = 0

    async def failing_enter(self):
        nonlocal counter
        counter += 1

        if counter == 3:
            raise ConnectionError("Connection failed")

        return await original_enter(self)

    monkeypatch.setattr(
        AsyncConnection,
        "__aenter__",
        failing_enter
    )

    with pytest.raises(ConnectionError):
        async with MultiConnectionManager(3):
            pass