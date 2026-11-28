# Python Advanced — WebSockets

Six Holberton tasks implementing asynchronous real-time communication:

| Task | File | Behavior |
| --- | --- | --- |
| 0 | `echo_server.py` | Echo the original message on port 8765 |
| 1 | `ws_client.py` | Send `demo` and print the response without a trailing newline |
| 2 | `validation_server.py` | Respond with `ERR:EMPTY` or `OK:<original message>` |
| 3 | `unicast_server.py` | Reply only to the sender, prefixed by `U:` |
| 4 | `broadcast_server.py` | Send a `B:`-prefixed reply to all connected clients |
| 5 | `asgi_server.py` | Starlette ASGI HTTP and WebSocket echo endpoints |

Install dependencies: `python -m pip install websockets starlette uvicorn`

Run a standalone server with `python echo_server.py`. Each standalone server
uses `127.0.0.1:8765`, so run only one at a time. The demo client connects to
that port with `python ws_client.py`. Run ASGI using
`uvicorn asgi_server:app --host 127.0.0.1 --port 8000`.
