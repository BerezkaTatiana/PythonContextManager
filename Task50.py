import asyncio
from contextlib import asynccontextmanager
import pytest

@asynccontextmanager

async def async_connection():
    connected = False

    async def send(message):
        if not connected:
            raise RuntimeError("There is no connection")
        print(f"Message sent: {message}")

    try:
        await asyncio.sleep(3)
        connected = True
        print("Connected")

        yield send

    finally:
        connected = False
        print("Disconnected")


async def main():
    async with async_connection() as send:
        await send("Hello")

asyncio.run(main())


@pytest.mark.asyncio
async def test_connection_established(capsys):
    async with async_connection() as send:
        captured = capsys.readouterr()
        assert captured.out == "Connected\n"

@pytest.mark.asyncio
async def test_send_message(capsys):
    async with async_connection() as send:
        await send("Hello")

    captured = capsys.readouterr()
    assert "Message sent: Hello" in captured.out

@pytest.mark.asyncio
async def test_connection_closed_after_exit(capsys):
    async with async_connection():
        pass

    captured = capsys.readouterr()
    assert "Disconnected" in captured.out

@pytest.mark.asyncio
async def test_connection_closed_after_exception(capsys):
    with pytest.raises(ValueError):
        async with async_connection() as send:
            raise ValueError("Something went wrong")

    captured = capsys.readouterr()
    assert "Disconnected" in captured.out