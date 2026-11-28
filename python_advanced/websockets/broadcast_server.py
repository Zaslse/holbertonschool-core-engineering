#!/usr/bin/env python3
"""WebSocket server broadcasting messages to connected clients."""

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def broadcast(message: str) -> None:
    """Send a prefixed message to all active connections."""
    for client in list(connected_clients):
        try:
            await client.send("B:" + message)
        except ConnectionClosed:
            connected_clients.discard(client)


async def handle_client(websocket) -> None:
    """Track client lifetime and broadcast its incoming messages."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await broadcast(message)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main() -> None:
    """Run the broadcast WebSocket server on IPv4 localhost."""
    async with websockets.serve(handle_client, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
