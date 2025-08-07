import requests
import json

def test_chat():
    url = "http://127.0.0.1:8000/chat"
    data = {"query": "What is the reminder for me?"}
    
    try:
        response = requests.post(url, json=data)
        if response.status_code == 200:
            result = response.json()
            print("Success!")
            print(f"Response: {result['response']}")
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_chat()