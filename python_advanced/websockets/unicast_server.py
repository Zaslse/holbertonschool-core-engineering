#!/usr/bin/env python3
"""WebSocket server providing one-to-one message replies."""

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def handle_client(websocket) -> None:
    """Reply only to the sending client and track connections."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await websocket.send("U:" + message)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main() -> None:
    """Run the unicast WebSocket server on IPv4 localhost."""
    async with websockets.serve(handle_client, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
