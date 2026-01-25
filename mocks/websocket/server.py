#!/usr/bin/env python3
"""
WebSocket Mock Server for testing
Supports: echo, broadcast, subscribe/publish patterns
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, Set

import websockets

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Connected clients
clients: Set = set()
subscriptions: Dict[str, Set] = {}  # channel -> clients

async def handle_message(websocket, message: str):
    """Handle incoming message"""
    try:
        data = json.loads(message)
        action = data.get("action", "echo")
        
        if action == "echo":
            # Echo back the message
            response = {
                "type": "echo",
                "data": data.get("data"),
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
        elif action == "subscribe":
            # Subscribe to a channel
            channel = data.get("channel", "default")
            if channel not in subscriptions:
                subscriptions[channel] = set()
            subscriptions[channel].add(websocket)
            
            response = {
                "type": "subscribed",
                "channel": channel,
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            logger.info(f"Client subscribed to channel: {channel}")
            
        elif action == "unsubscribe":
            # Unsubscribe from a channel
            channel = data.get("channel", "default")
            if channel in subscriptions:
                subscriptions[channel].discard(websocket)
                
            response = {
                "type": "unsubscribed",
                "channel": channel,
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
        elif action == "publish":
            # Publish message to a channel
            channel = data.get("channel", "default")
            payload = data.get("data")
            
            if channel in subscriptions:
                broadcast_msg = {
                    "type": "message",
                    "channel": channel,
                    "data": payload,
                    "timestamp": datetime.utcnow().isoformat()
                }
                await asyncio.gather(*[
                    client.send(json.dumps(broadcast_msg))
                    for client in subscriptions[channel]
                    if client.open
                ])
                
            response = {
                "type": "published",
                "channel": channel,
                "recipients": len(subscriptions.get(channel, set())),
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
        elif action == "broadcast":
            # Broadcast to all clients
            payload = data.get("data")
            broadcast_msg = {
                "type": "broadcast",
                "data": payload,
                "timestamp": datetime.utcnow().isoformat()
            }
            await asyncio.gather(*[
                client.send(json.dumps(broadcast_msg))
                for client in clients
                if client.open
            ])
            
        elif action == "ping":
            # Ping/pong
            response = {
                "type": "pong",
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
        elif action == "status":
            # Server status
            response = {
                "type": "status",
                "clients": len(clients),
                "channels": list(subscriptions.keys()),
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
        else:
            # Unknown action
            response = {
                "type": "error",
                "message": f"Unknown action: {action}",
                "timestamp": datetime.utcnow().isoformat()
            }
            await websocket.send(json.dumps(response))
            
    except json.JSONDecodeError:
        # Not JSON, echo as plain text
        response = {
            "type": "echo",
            "data": message,
            "timestamp": datetime.utcnow().isoformat()
        }
        await websocket.send(json.dumps(response))


async def handler(websocket):
    """Handle WebSocket connection"""
    clients.add(websocket)
    logger.info(f"Client connected. Total clients: {len(clients)}")
    
    # Send welcome message
    welcome = {
        "type": "connected",
        "message": "Welcome to WebSocket Mock Server",
        "actions": ["echo", "subscribe", "unsubscribe", "publish", "broadcast", "ping", "status"],
        "timestamp": datetime.utcnow().isoformat()
    }
    await websocket.send(json.dumps(welcome))
    
    try:
        async for message in websocket:
            await handle_message(websocket, message)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # Cleanup
        clients.discard(websocket)
        for channel in subscriptions.values():
            channel.discard(websocket)
        logger.info(f"Client disconnected. Total clients: {len(clients)}")


async def periodic_heartbeat():
    """Send periodic heartbeat to all clients"""
    while True:
        await asyncio.sleep(30)  # Every 30 seconds
        if clients:
            heartbeat = {
                "type": "heartbeat",
                "timestamp": datetime.utcnow().isoformat()
            }
            await asyncio.gather(*[
                client.send(json.dumps(heartbeat))
                for client in clients
                if client.open
            ], return_exceptions=True)


async def main():
    """Start WebSocket server"""
    port = 8765
    
    # Start heartbeat task
    asyncio.create_task(periodic_heartbeat())
    
    async with websockets.serve(handler, "0.0.0.0", port):
        logger.info(f"🚀 WebSocket Mock Server running on port {port}")
        await asyncio.Future()  # Run forever


if __name__ == "__main__":
    asyncio.run(main())
