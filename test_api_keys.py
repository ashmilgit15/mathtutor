#!/usr/bin/env python3
"""
API Keys Test Script
Test your OpenAI and WolframAlpha API keys
"""

import os
import requests
from decouple import config

def test_openai_key():
    """Test OpenAI API key"""
    print("Testing OpenAI API Key...")
    
    try:
        api_key = config('OPENAI_API_KEY', default='your-openai-api-key-here')
        
        if api_key == 'your-openai-api-key-here':
            print("OpenAI API key not configured")
            return False
        
        # Test with a simple request
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            'model': 'gpt-3.5-turbo',
            'messages': [{'role': 'user', 'content': 'What is 2+2?'}],
            'max_tokens': 50
        }
        
        response = requests.post(
            'https://api.openai.com/v1/chat/completions',
            headers=headers,
            json=data,
            timeout=10
        )
        
        if response.status_code == 200:
            print("OpenAI API key is working!")
            result = response.json()
            answer = result['choices'][0]['message']['content']
            print(f"   Test response: {answer}")
            return True
        else:
            print(f"OpenAI API error: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"OpenAI API test failed: {e}")
        return False

def test_wolfram_key():
    """Test WolframAlpha API key"""
    print("\nTesting WolframAlpha API Key...")
    
    try:
        app_id = config('WOLFRAM_APP_ID', default='your-wolfram-app-id-here')
        
        if app_id == 'your-wolfram-app-id-here':
            print("WolframAlpha API key not configured")
            return False
        
        # Test with a simple math query
        url = f"http://api.wolframalpha.com/v2/query"
        params = {
            'input': '2+2',
            'appid': app_id,
            'format': 'plaintext'
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            print("WolframAlpha API key is working!")
            # Parse the response to get the result
            content = response.text
            if 'plaintext' in content and '4' in content:
                print("   Test response: 2+2 = 4")
            return True
        else:
            print(f"WolframAlpha API error: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"WolframAlpha API test failed: {e}")
        return False

def main():
    """Main test function"""
    print("API Keys Test Script")
    print("=" * 50)
    
    # Check if .env file exists
    env_file = "math_tutor_backend/.env"
    if not os.path.exists(env_file):
        print(f"Environment file not found: {env_file}")
        print("Please create the .env file first with your API keys.")
        return
    
    print(f"Found environment file: {env_file}")
    
    # Test API keys
    openai_ok = test_openai_key()
    wolfram_ok = test_wolfram_key()
    
    print("\n" + "=" * 50)
    print("Test Results:")
    print(f"OpenAI API: {'Working' if openai_ok else 'Not working'}")
    print(f"WolframAlpha API: {'Working' if wolfram_ok else 'Not working'}")
    
    if openai_ok and wolfram_ok:
        print("\nAll API keys are working! Your Math Tutor is ready for AI features.")
    elif openai_ok or wolfram_ok:
        print("\nSome API keys are working. You'll have partial AI functionality.")
    else:
        print("\nNo API keys are working. Check your configuration.")
        print("\nNext steps:")
        print("1. Verify your API keys are correct")
        print("2. Check your .env file format")
        print("3. Ensure you have internet connection")
        print("4. Check if you have remaining credits/quota")

if __name__ == "__main__":
    main()
