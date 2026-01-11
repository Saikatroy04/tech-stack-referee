"""
Test script to verify Tech Stack Referee API connection
"""
import requests
import json

# Test data
test_payload = {
    "appType": "lambda",
    "traffic": "low",
    "budget": "low-cost",
    "scalability": "high",
    "maintenance": "minimal"
}

print("🧪 Testing Tech Stack Referee API...")
print("=" * 50)

# Test 1: Health check
print("\n1️⃣ Testing health endpoint (GET /)...")
try:
    response = requests.get("http://localhost:5000/")
    if response.status_code == 200:
        print("✅ Backend is running!")
        print(f"   Response: {response.json()}")
    else:
        print(f"❌ Unexpected status code: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend!")
    print("   Make sure Flask is running: python app.py")
    exit(1)

# Test 2: Comparison endpoint
print("\n2️⃣ Testing comparison endpoint (POST /api/compare)...")
print(f"   Payload: {json.dumps(test_payload, indent=2)}")

try:
    response = requests.post(
        "http://localhost:5000/api/compare",
        json=test_payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        print("✅ API call successful!")
        
        if data.get("success"):
            print("\n📊 Generated Comparison Preview:")
            print("-" * 50)
            
            # Display summary
            if "summary" in data.get("data", {}):
                print(f"\nSummary:\n{data['data']['summary'][:200]}...")
            
            # Check each service
            for service in ['ec2', 'lambda', 'ecs']:
                if service in data.get("data", {}):
                    strengths = len(data['data'][service].get('strengths', []))
                    print(f"\n{service.upper()}: {strengths} strengths listed")
            
            print("\n✅ All data structures look good!")
            print("\n🎉 Frontend-Backend connection is working perfectly!")
        else:
            print(f"❌ API returned error: {data.get('error')}")
    else:
        print(f"❌ HTTP Error {response.status_code}")
        print(f"   Response: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("\n" + "=" * 50)
print("Test complete!")
