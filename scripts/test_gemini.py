#!/usr/bin/env python3
"""
Test Google Gemini API connectivity and basic chat completion.

This script validates:
- API key is loaded correctly
- Gemini API is accessible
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
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

def test_gemini():
    """Test Gemini API with a simple chat completion."""
    
    print("=" * 60)
    print("Testing Google Gemini 2.5 Flash API")
    print("=" * 60)
    
    # Check API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ ERROR: GOOGLE_API_KEY not found in .env")
        print("   Get your API key from: https://ai.google.dev/")
        return False
    
    print(f"✓ API key loaded: {api_key[:10]}...{api_key[-4:]}")
    
    try:
        # Initialize client
        print("\n1. Initializing Gemini client...")
        client = genai.Client(api_key=api_key)
        print("   ✓ Client initialized")
        
        # Test basic chat completion
        print("\n2. Testing basic chat completion...")
        test_prompt = "What is 2+2? Answer in one short sentence."
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=test_prompt,
            config=types.GenerateContentConfig(
                temperature=0.0,
                max_output_tokens=100,
            )
        )
        
        print(f"   ✓ Response received")
        print(f"\n   Prompt: {test_prompt}")
        print(f"   Response: {response.text}")
        
        # Check usage statistics if available
        if hasattr(response, 'usage_metadata') and response.usage_metadata:
            usage = response.usage_metadata
            print(f"\n3. Token Usage:")
            print(f"   Prompt tokens: {usage.prompt_token_count}")
            print(f"   Response tokens: {usage.candidates_token_count}")
            print(f"   Total tokens: {usage.total_token_count}")
        
        # Test with system instruction
        print("\n4. Testing with system instruction...")
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents="Explain supply chain management in 10 words.",
            config=types.GenerateContentConfig(
                temperature=0.0,
                max_output_tokens=50,
                system_instruction="You are a concise expert in supply chain management.",
            )
        )
        print(f"   ✓ Response: {response.text}")
        
        print("\n" + "=" * 60)
        print("✅ All Gemini tests passed!")
        print("=" * 60)
        print("\nRate Limits (Free Tier):")
        print("  • 1,000 requests per minute")
        print("  • 10,000 requests per day")
        print("  • 1,000,000 tokens per minute")
        print("  • Unlimited daily tokens")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {type(e).__name__}")
        print(f"   {str(e)}")
        return False

if __name__ == "__main__":
    success = test_gemini()
    sys.exit(0 if success else 1)
