"""
API Test - Kiểm tra các endpoint API
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from api import app

def test_api():
    """Test API endpoints"""
    client = app.test_client()
    
    print("\n🧪 Testing API Endpoints...\n")
    
    # Test health check
    print("1️⃣ Testing /api/health")
    response = client.get('/api/health')
    assert response.status_code == 200
    print(f"   ✅ Status: {response.json['status']}\n")
    
    # Test chat endpoint
    print("2️⃣ Testing /api/chat")
    response = client.post('/api/chat', json={
        'user_id': 'test_user',
        'message': 'Hello bot'
    })
    assert response.status_code == 200
    data = response.json
    print(f"   📤 User: {data['user_message']}")
    print(f"   🤖 Bot: {data['bot_response']}\n")
    
    # Test learn endpoint
    print("3️⃣ Testing /api/learn")
    response = client.post('/api/learn', json={
        'keyword': 'test',
        'response': 'This is a test'
    })
    assert response.status_code == 200
    print(f"   ✅ Learned: {response.json['keyword']}\n")
    
    # Test history endpoint
    print("4️⃣ Testing /api/history")
    response = client.get('/api/history?user_id=test_user')
    assert response.status_code == 200
    history = response.json['history']
    print(f"   ✅ History entries: {len(history)}\n")
    
    print("✅ All API tests passed!")

if __name__ == '__main__':
    test_api()
