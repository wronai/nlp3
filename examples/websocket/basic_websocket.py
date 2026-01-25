#!/usr/bin/env python3
"""
WebSocket Testing Examples

Demonstrates various WebSocket testing scenarios:
- Basic connection and echo
- Pub/Sub pattern
- Broadcasting
- Error handling
- Multiple connections
"""

import asyncio
import os
import json
from src.api_tester import (
    APIEndpoint,
    ValidationRule,
    WebSocketAdapter,
)


# =============================================================================
# Example 1: Basic Echo
# =============================================================================

async def example_basic_echo():
    """Basic WebSocket echo test"""
    print("\n" + "="*60)
    print("Example 1: Basic Echo")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Echo Test",
        url="",
        body={
            "action": "echo",
            "data": {"message": "Hello WebSocket!"}
        },
        timeout=10.0,
        validations=[
            ValidationRule(name="type_echo", path="$.type", expected="echo"),
            ValidationRule(name="has_data", path="$.data", type_check="object"),
            ValidationRule(name="message_echoed", path="$.data.message", expected="Hello WebSocket!"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Response: {result.response_body}")
    
    return result


# =============================================================================
# Example 2: Ping/Pong
# =============================================================================

async def example_ping_pong():
    """WebSocket ping/pong test"""
    print("\n" + "="*60)
    print("Example 2: Ping/Pong")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Ping Test",
        url="",
        body={"action": "ping"},
        timeout=5.0,
        validations=[
            ValidationRule(name="type_pong", path="$.type", expected="pong"),
            ValidationRule(name="has_timestamp", path="$.timestamp", type_check="string"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Pong received: {result.response_body}")
    
    return result


# =============================================================================
# Example 3: Server Status
# =============================================================================

async def example_server_status():
    """Get WebSocket server status"""
    print("\n" + "="*60)
    print("Example 3: Server Status")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Server Status",
        url="",
        body={"action": "status"},
        timeout=5.0,
        validations=[
            ValidationRule(name="type_status", path="$.type", expected="status"),
            ValidationRule(name="has_clients", path="$.clients", type_check="integer"),
            ValidationRule(name="has_channels", path="$.channels", type_check="array"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Server status: {result.response_body}")
    
    return result


# =============================================================================
# Example 4: Subscribe to Channel
# =============================================================================

async def example_subscribe():
    """Subscribe to a channel"""
    print("\n" + "="*60)
    print("Example 4: Subscribe to Channel")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Subscribe to Channel",
        url="",
        body={
            "action": "subscribe",
            "channel": "notifications"
        },
        timeout=5.0,
        validations=[
            ValidationRule(name="type_subscribed", path="$.type", expected="subscribed"),
            ValidationRule(name="channel_name", path="$.channel", expected="notifications"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Subscribed: {result.response_body}")
    
    return result


# =============================================================================
# Example 5: Publish to Channel
# =============================================================================

async def example_publish():
    """Publish message to a channel"""
    print("\n" + "="*60)
    print("Example 5: Publish to Channel")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    # First subscribe
    subscribe_endpoint = APIEndpoint(
        name="Subscribe First",
        url="",
        body={"action": "subscribe", "channel": "test-channel"},
        timeout=5.0,
    )
    await adapter.execute(subscribe_endpoint)
    
    # Then publish
    publish_endpoint = APIEndpoint(
        name="Publish Message",
        url="",
        body={
            "action": "publish",
            "channel": "test-channel",
            "data": {
                "event": "user_joined",
                "user": "TestUser"
            }
        },
        timeout=5.0,
        validations=[
            ValidationRule(name="type_published", path="$.type", expected="published"),
            ValidationRule(name="channel_name", path="$.channel", expected="test-channel"),
        ]
    )
    
    result = await adapter.execute(publish_endpoint)
    print(f"Status: {result.status.value}")
    print(f"Published: {result.response_body}")
    
    return result


# =============================================================================
# Example 6: Broadcast Message
# =============================================================================

async def example_broadcast():
    """Broadcast message to all clients"""
    print("\n" + "="*60)
    print("Example 6: Broadcast Message")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Broadcast",
        url="",
        body={
            "action": "broadcast",
            "data": {
                "type": "announcement",
                "message": "Hello everyone!"
            }
        },
        timeout=5.0,
        validations=[
            ValidationRule(name="has_type", path="$.type", type_check="string"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Broadcast result: {result.response_body}")
    
    return result


# =============================================================================
# Example 7: Error Handling - Unknown Action
# =============================================================================

async def example_error_handling():
    """Test error handling for unknown actions"""
    print("\n" + "="*60)
    print("Example 7: Error Handling")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    endpoint = APIEndpoint(
        name="Unknown Action",
        url="",
        body={"action": "invalid_action"},
        timeout=5.0,
        validations=[
            ValidationRule(name="type_error", path="$.type", expected="error"),
            ValidationRule(name="has_message", path="$.message", type_check="string"),
        ]
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Error response: {result.response_body}")
    
    return result


# =============================================================================
# Example 8: Plain Text Echo
# =============================================================================

async def example_plain_text():
    """Echo plain text (non-JSON)"""
    print("\n" + "="*60)
    print("Example 8: Plain Text Echo")
    print("="*60)
    
    import websockets
    
    try:
        async with websockets.connect("ws://localhost:8765") as ws:
            # Skip welcome message
            await ws.recv()
            
            # Send plain text
            await ws.send("Hello, plain text!")
            response = await ws.recv()
            
            print(f"Sent: 'Hello, plain text!'")
            print(f"Received: {response}")
            
    except Exception as e:
        print(f"Error: {e}")


# =============================================================================
# Example 9: Multiple Messages
# =============================================================================

async def example_multiple_messages():
    """Send multiple messages in sequence"""
    print("\n" + "="*60)
    print("Example 9: Multiple Messages")
    print("="*60)
    
    import websockets
    
    messages = [
        {"action": "ping"},
        {"action": "status"},
        {"action": "echo", "data": {"count": 1}},
        {"action": "echo", "data": {"count": 2}},
        {"action": "echo", "data": {"count": 3}},
    ]
    
    try:
        async with websockets.connect("ws://localhost:8765") as ws:
            # Skip welcome message
            welcome = await ws.recv()
            print(f"Connected: {json.loads(welcome).get('type')}")
            
            for msg in messages:
                await ws.send(json.dumps(msg))
                response = await ws.recv()
                data = json.loads(response)
                print(f"  {msg.get('action')}: {data.get('type')}")
                
    except Exception as e:
        print(f"Error: {e}")


# =============================================================================
# Example 10: Real-time Chat Simulation
# =============================================================================

async def example_chat_simulation():
    """Simulate real-time chat"""
    print("\n" + "="*60)
    print("Example 10: Real-time Chat Simulation")
    print("="*60)
    
    import websockets
    
    async def chat_client(name: str, messages: list):
        """Simulate a chat client"""
        try:
            async with websockets.connect("ws://localhost:8765") as ws:
                # Skip welcome
                await ws.recv()
                
                # Subscribe to chat channel
                await ws.send(json.dumps({
                    "action": "subscribe",
                    "channel": "chat"
                }))
                await ws.recv()
                
                # Send messages
                for msg in messages:
                    await ws.send(json.dumps({
                        "action": "publish",
                        "channel": "chat",
                        "data": {
                            "from": name,
                            "text": msg
                        }
                    }))
                    await ws.recv()
                    print(f"  [{name}]: {msg}")
                    await asyncio.sleep(0.1)
                    
        except Exception as e:
            print(f"  [{name}] Error: {e}")
    
    # Simulate two users chatting
    await asyncio.gather(
        chat_client("Alice", ["Hello!", "How are you?"]),
        chat_client("Bob", ["Hi Alice!", "I'm good, thanks!"]),
    )


# =============================================================================
# Example 11: Connection Timeout
# =============================================================================

async def example_timeout():
    """Test connection timeout"""
    print("\n" + "="*60)
    print("Example 11: Connection Timeout")
    print("="*60)
    
    adapter = WebSocketAdapter(os.getenv("WEBSOCKET_URL", "ws://localhost:8765"))
    
    # This should work normally
    endpoint = APIEndpoint(
        name="Normal Request",
        url="",
        body={"action": "ping"},
        timeout=2.0,  # Short timeout
    )
    
    result = await adapter.execute(endpoint)
    print(f"Status: {result.status.value}")
    print(f"Response time: {result.response_time_ms:.2f}ms")
    
    return result


# =============================================================================
# Main Runner
# =============================================================================

async def run_all_examples():
    """Run all WebSocket examples"""
    print("\n" + "="*60)
    print("🚀 WEBSOCKET API EXAMPLES")
    print("="*60)
    
    try:
        await example_basic_echo()
        await example_ping_pong()
        await example_server_status()
        await example_subscribe()
        await example_publish()
        await example_broadcast()
        await example_error_handling()
        await example_plain_text()
        await example_multiple_messages()
        await example_chat_simulation()
        await example_timeout()
        
        print("\n" + "="*60)
        print("✅ All WebSocket examples completed!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure the WebSocket mock server is running on port 8765")
        print("Run: docker-compose up websocket-mock")


if __name__ == "__main__":
    asyncio.run(run_all_examples())
