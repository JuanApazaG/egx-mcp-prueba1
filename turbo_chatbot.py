"""
Turbo Chatbot Integration for MCP Server
Connects to a chatbot API endpoint
"""

import requests
import json
from typing import Optional


def call_turbo_chatbot(
    message: str,
    session_id: str = "user-123",
    latitude: float = -17.7833,
    longitude: float = -63.1821,
    use_tools: bool = True
) -> str:
    """
    Connects to the Turbo chatbot API
    
    Args:
        message: The user's message to send to the chatbot
        session_id: Session identifier (default: user-123)
        latitude: Location latitude (default: -17.7833)
        longitude: Location longitude (default: -63.1821)
        use_tools: Whether to use tools in the chatbot (default: True)
    
    Returns:
        The chatbot's response as a string
    """
    
    # API endpoint
    url = "http://localhost:8000/api/chatbot/chat"
    
    # Payload with the required data
    payload = {
        "latitude": latitude,
        "longitude": longitude,
        "message": message,
        "session_id": session_id,
        "use_tools": use_tools
    }
    
    try:
        print(f"[DEBUG] Sending request to {url}")
        print(f"[DEBUG] Payload: {payload}")
        
        # Make the POST request with longer timeout
        response = requests.post(
            url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=120  # Increased to 120 seconds (2 minutes)
        )
        
        print(f"[DEBUG] Response status code: {response.status_code}")
        
        # Check if request was successful
        response.raise_for_status()
        
        # Parse the JSON response
        result = response.json()
        print(f"[DEBUG] Response received: {result}")
        
        # Return the response (adjust based on API response structure)
        if isinstance(result, dict):
            # Try multiple possible response field names
            return (result.get("response") or 
                   result.get("message") or 
                   result.get("answer") or 
                   result.get("reply") or 
                   str(result))
        else:
            return str(result)
            
    except requests.exceptions.Timeout:
        return f"⏱️ Error: The chatbot took too long to respond (timeout after 120 seconds). Please check if the server at {url} is running and responsive."
    except requests.exceptions.ConnectionError:
        return f"🔌 Error: Could not connect to the chatbot server at {url}. Please verify:\n1. The server is running\n2. The URL is correct\n3. There are no firewall issues"
    except requests.exceptions.HTTPError as e:
        return f"❌ HTTP Error {response.status_code}: {str(e)}\nResponse: {response.text}"
    except requests.exceptions.RequestException as e:
        return f"🚫 Error connecting to Turbo chatbot: {str(e)}"
    except json.JSONDecodeError as e:
        return f"📄 Error parsing chatbot response: {str(e)}\nRaw response: {response.text}"
    except Exception as e:
        return f"⚠️ Unexpected error: {str(e)}"