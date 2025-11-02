#!/usr/bin/env python3
"""
Test Mistral AI API connectivity and basic chat completion.

This script validates:
- API key is loaded correctly
- Mistral API is accessible
- Basic chat completion works
- Token usage tracking
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
from mistralai import Mistral

# Load environment variables
load_dotenv()

def test_mistral():
    """Test Mistral API with a simple chat completion."""
    
    print("=" * 60)
    print("Testing Mistral AI API (Free Tier)")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        print("❌ ERROR: MISTRAL_API_KEY not found in .env")
        print("   Get your API key from: https://console.mistral.ai/")
        return False
    
    print(f"✓ API key loaded: {api_key[:10]}...{api_key[-4:]}")
    
    try:
        # Initialize client
        print("\n1. Initializing Mistral client...")
        client = Mistral(api_key=api_key)
        print("   ✓ Client initialized")
        
        # Test basic chat completion
        print("\n2. Testing basic chat completion...")
        test_prompt = "What is 2+2? Answer in one short sentence."
        
        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[
                {
                    "role": "user",
                    "content": test_prompt
                }
            ],
            temperature=0.0,
            max_tokens=100,
        )
        
        print(f"   ✓ Response received")
        print(f"\n   Prompt: {test_prompt}")
        print(f"   Response: {response.choices[0].message.content}")
        
        # Check usage statistics
        if hasattr(response, 'usage') and response.usage:
            usage = response.usage
            print(f"\n3. Token Usage:")
            print(f"   Prompt tokens: {usage.prompt_tokens}")
            print(f"   Response tokens: {usage.completion_tokens}")
            print(f"   Total tokens: {usage.total_tokens}")
        
        # Test with system message
        print("\n4. Testing with system message...")
        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[
                {
                    "role": "system",
                    "content": "You are a concise expert in supply chain management."
                },
                {
                    "role": "user",
                    "content": "Explain supply chain management in 10 words."
                }
            ],
            temperature=0.0,
            max_tokens=50,
        )
        print(f"   ✓ Response: {response.choices[0].message.content}")
        
        print("\n" + "=" * 60)
        print("✅ All Mistral tests passed!")
        print("=" * 60)
        print("\nRate Limits (Free Tier):")
        print("  • 1 request per second (RPS)")
        print("  • ~60 requests per minute")
        print("  • 500,000 tokens per minute")
        print("  • No explicit daily token limit")
        print("\n⚠️  Note: Free tier requires 1-second delay between requests")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {type(e).__name__}")
        print(f"   {str(e)}")
        return False

if __name__ == "__main__":
    success = test_mistral()
    sys.exit(0 if success else 1)
