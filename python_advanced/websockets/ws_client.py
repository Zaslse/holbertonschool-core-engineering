#!/usr/bin/env python3
"""Minimal WebSocket client for sending and receiving one message."""

import asyncio
import websockets


async def connect_and_send(uri: str, text: str) -> str:
    """Send one text message and return the server's response."""
    async with websockets.connect(uri) as websocket:
        await websocket.send(text)
        response = await websocket.recv()
        return response


async def main() -> None:
    """Send a demo message and print the reply without a newline."""
    response = await connect_and_send("ws://127.0.0.1:8765", "demo")
    print(response, end="")


if __name__ == "__main__":
    asyncio.run(main())
