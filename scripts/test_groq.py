#!/usr/bin/env python3
"""
Test Groq API connectivity and basic chat completion.

This script validates:
- API key is loaded correctly
- Groq API is accessible
- Basic chat completion works
- Token usage tracking
- Ultra-fast inference speed
"""

import os
import sys
import time
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

def test_groq():
    """Test Groq API with a simple chat completion."""
    
    print("=" * 60)
    print("Testing Groq API (Ultra-Fast Inference)")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ ERROR: GROQ_API_KEY not found in .env")
        print("   Get your API key from: https://console.groq.com/")
        return False
    
    print(f"✓ API key loaded: {api_key[:10]}...{api_key[-4:]}")
    
    try:
        # Initialize client
        print("\n1. Initializing Groq client...")
        client = Groq(api_key=api_key)
        print("   ✓ Client initialized")
        
        # Test basic chat completion with timing
        print("\n2. Testing basic chat completion (with speed measurement)...")
        test_prompt = "What is 2+2? Answer in one short sentence."
        
        start_time = time.time()
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": test_prompt
                }
            ],
            temperature=0.0,
            max_tokens=100,
        )
        elapsed = time.time() - start_time
        
        print(f"   ✓ Response received in {elapsed:.3f} seconds")
        print(f"\n   Prompt: {test_prompt}")
        print(f"   Response: {response.choices[0].message.content}")
        
        # Check usage statistics
        if hasattr(response, 'usage') and response.usage:
            usage = response.usage
            tokens_per_sec = usage.completion_tokens / elapsed if elapsed > 0 else 0
            print(f"\n3. Token Usage & Performance:")
            print(f"   Prompt tokens: {usage.prompt_tokens}")
            print(f"   Response tokens: {usage.completion_tokens}")
            print(f"   Total tokens: {usage.total_tokens}")
            print(f"   ⚡ Inference speed: ~{tokens_per_sec:.0f} tokens/second")
        
        # Check for x_groq metadata (rate limit info)
        if hasattr(response, 'x_groq') and response.x_groq:
            print(f"\n4. Groq Metadata:")
            if hasattr(response.x_groq, 'id'):
                print(f"   Request ID: {response.x_groq.id}")
        
        # Test with system message
        print("\n5. Testing with system message...")
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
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
        print("✅ All Groq tests passed!")
        print("=" * 60)
        print("\nRate Limits (Free Tier):")
        print("  • 60 requests per minute")
        print("  • 1,000 requests per day")
        print("  • 10,000 tokens per minute")
        print("  • 300,000 tokens per day (DAILY CAP)")
        print("\n⚡ Ultra-Fast: ~250 tokens/sec (custom LPU hardware)")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {type(e).__name__}")
        print(f"   {str(e)}")
        
        # Check for rate limit errors
        if "429" in str(e) or "rate" in str(e).lower():
            print("\n   This is a rate limit error. Possible causes:")
            print("   • Too many requests in short time")
            print("   • Daily token limit (300k) exceeded")
            print("   • Try again in a few seconds")
        
        return False

if __name__ == "__main__":
    success = test_groq()
    sys.exit(0 if success else 1)
