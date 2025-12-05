"""
WebSocket Router

Real-time communication endpoints using WebSocket.
Perfect for chat applications, live notifications, real-time AI responses, etc.

Examples:
- Real-time chat
- Live notifications
- AI streaming responses
- Live data updates
- Collaborative features
"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, status
from typing import List, Dict
import json
from datetime import datetime
from apps.users.models import User
from fastapi_app.dependencies import get_current_user_ws


router = APIRouter()


# ============================================================================
# Connection Manager
# ============================================================================

class ConnectionManager:
    """
    Manages WebSocket connections.
    Handles multiple clients and broadcasting messages.
    """
    
    def __init__(self):
        # Store active connections: {user_id: [websocket1, websocket2, ...]}
        self.active_connections: Dict[str, List[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str):
        """Accept and store a new WebSocket connection."""
        await websocket.accept()
        if user_id not in self.active_connections:
            self.active_connections[user_id] = []
        self.active_connections[user_id].append(websocket)
    
    def disconnect(self, websocket: WebSocket, user_id: str):
        """Remove a WebSocket connection."""
        if user_id in self.active_connections:
            self.active_connections[user_id].remove(websocket)
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        """Send a message to a specific WebSocket connection."""
        await websocket.send_text(message)
    
    async def send_to_user(self, message: str, user_id: str):
        """Send a message to all connections of a specific user."""
        if user_id in self.active_connections:
            for connection in self.active_connections[user_id]:
                await connection.send_text(message)
    
    async def broadcast(self, message: str):
        """Broadcast a message to all connected clients."""
        for user_connections in self.active_connections.values():
            for connection in user_connections:
                await connection.send_text(message)
    
    def get_active_users(self) -> List[str]:
        """Get list of currently connected user IDs."""
        return list(self.active_connections.keys())
    
    def get_connection_count(self) -> int:
        """Get total number of active connections."""
        return sum(len(connections) for connections in self.active_connections.values())


# Initialize connection manager
manager = ConnectionManager()


# ============================================================================
# WebSocket Endpoints
# ============================================================================

@router.websocket("/ws/echo")
async def websocket_echo(websocket: WebSocket):
    """
    Simple echo WebSocket endpoint (no authentication required).
    
    Usage:
        const ws = new WebSocket('ws://localhost:8000/ws/echo');
        ws.onmessage = (event) => console.log(event.data);
        ws.send('Hello');
    """
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except WebSocketDisconnect:
        pass


@router.websocket("/ws/chat/{user_id}")
async def websocket_chat(websocket: WebSocket, user_id: str):
    """
    Authenticated chat WebSocket endpoint.
    
    Requires authentication token in query params:
        ws://localhost:8000/ws/chat/user123?token=your_jwt_token
    
    Message format (JSON):
        {
            "type": "message",
            "content": "Hello!",
            "timestamp": "2024-01-01T12:00:00"
        }
    """
    # Note: For production, implement proper token validation
    # For now, accepting connection with user_id
    await manager.connect(websocket, user_id)
    
    # Send welcome message
    welcome_msg = {
        "type": "system",
        "content": f"Welcome! You are connected as {user_id}",
        "timestamp": datetime.now().isoformat(),
        "active_users": manager.get_active_users(),
        "total_connections": manager.get_connection_count()
    }
    await manager.send_personal_message(json.dumps(welcome_msg), websocket)
    
    # Notify others
    join_msg = {
        "type": "system",
        "content": f"User {user_id} joined the chat",
        "timestamp": datetime.now().isoformat()
    }
    await manager.broadcast(json.dumps(join_msg))
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            
            try:
                message = json.loads(data)
                message_type = message.get("type", "message")
                
                if message_type == "message":
                    # Broadcast message to all users
                    broadcast_msg = {
                        "type": "message",
                        "user_id": user_id,
                        "content": message.get("content", ""),
                        "timestamp": datetime.now().isoformat()
                    }
                    await manager.broadcast(json.dumps(broadcast_msg))
                
                elif message_type == "ping":
                    # Respond to ping
                    pong_msg = {
                        "type": "pong",
                        "timestamp": datetime.now().isoformat()
                    }
                    await manager.send_personal_message(json.dumps(pong_msg), websocket)
                
                elif message_type == "get_users":
                    # Send list of active users
                    users_msg = {
                        "type": "users",
                        "active_users": manager.get_active_users(),
                        "total_connections": manager.get_connection_count(),
                        "timestamp": datetime.now().isoformat()
                    }
                    await manager.send_personal_message(json.dumps(users_msg), websocket)
                
            except json.JSONDecodeError:
                # Handle plain text messages
                broadcast_msg = {
                    "type": "message",
                    "user_id": user_id,
                    "content": data,
                    "timestamp": datetime.now().isoformat()
                }
                await manager.broadcast(json.dumps(broadcast_msg))
    
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)
        leave_msg = {
            "type": "system",
            "content": f"User {user_id} left the chat",
            "timestamp": datetime.now().isoformat()
        }
        await manager.broadcast(json.dumps(leave_msg))


@router.websocket("/ws/notifications/{user_id}")
async def websocket_notifications(websocket: WebSocket, user_id: str):
    """
    Real-time notifications WebSocket endpoint.
    
    Usage:
        const ws = new WebSocket('ws://localhost:8000/ws/notifications/user123');
        ws.onmessage = (event) => {
            const notification = JSON.parse(event.data);
            console.log(notification);
        };
    
    Notification format:
        {
            "type": "notification",
            "title": "New Message",
            "message": "You have a new message",
            "priority": "high",
            "timestamp": "2024-01-01T12:00:00"
        }
    """
    await manager.connect(websocket, user_id)
    
    # Send connection confirmation
    confirm_msg = {
        "type": "connected",
        "message": "Notification channel connected",
        "user_id": user_id,
        "timestamp": datetime.now().isoformat()
    }
    await manager.send_personal_message(json.dumps(confirm_msg), websocket)
    
    try:
        while True:
            # Keep connection alive and listen for messages
            data = await websocket.receive_text()
            
            # Echo back for testing
            response = {
                "type": "ack",
                "message": "Notification received",
                "timestamp": datetime.now().isoformat()
            }
            await manager.send_personal_message(json.dumps(response), websocket)
    
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)


@router.websocket("/ws/stream")
async def websocket_stream(websocket: WebSocket):
    """
    Streaming WebSocket endpoint (perfect for AI responses).
    
    Usage for AI streaming:
        const ws = new WebSocket('ws://localhost:8000/ws/stream');
        ws.onmessage = (event) => {
            // Append streaming text to UI
            document.getElementById('output').textContent += event.data;
        };
        ws.send(JSON.stringify({prompt: "Tell me a story"}));
    """
    await websocket.accept()
    
    try:
        while True:
            data = await websocket.receive_text()
            
            try:
                request = json.loads(data)
                prompt = request.get("prompt", "")
                
                # Simulate streaming response (replace with actual AI model)
                response_text = f"Streaming response for: {prompt}"
                
                # Stream word by word
                for word in response_text.split():
                    await websocket.send_text(word + " ")
                    # Add small delay for streaming effect (remove in production)
                    import asyncio
                    await asyncio.sleep(0.1)
                
                # Send completion signal
                await websocket.send_json({
                    "type": "complete",
                    "timestamp": datetime.now().isoformat()
                })
            
            except json.JSONDecodeError:
                await websocket.send_text(f"Error: Invalid JSON format")
    
    except WebSocketDisconnect:
        pass


# ============================================================================
# Helper Functions (for sending notifications from other parts of the app)
# ============================================================================

async def send_notification_to_user(user_id: str, notification: dict):
    """
    Send a notification to a specific user.
    
    Can be called from anywhere in your application:
        await send_notification_to_user("user123", {
            "type": "notification",
            "title": "New Message",
            "message": "You have a new message"
        })
    """
    notification["timestamp"] = datetime.now().isoformat()
    await manager.send_to_user(json.dumps(notification), user_id)


async def broadcast_notification(notification: dict):
    """
    Broadcast a notification to all connected users.
    
    Usage:
        await broadcast_notification({
            "type": "announcement",
            "message": "System maintenance in 10 minutes"
        })
    """
    notification["timestamp"] = datetime.now().isoformat()
    await manager.broadcast(json.dumps(notification))


def get_online_users() -> List[str]:
    """Get list of currently online users."""
    return manager.get_active_users()


def get_connection_stats() -> dict:
    """Get WebSocket connection statistics."""
    return {
        "active_users": len(manager.get_active_users()),
        "total_connections": manager.get_connection_count(),
        "users": manager.get_active_users()
    }
