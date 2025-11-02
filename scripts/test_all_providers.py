#!/usr/bin/env python3
"""
Test all LLM providers (Gemini, Mistral, Groq) connectivity.

This script runs all three provider tests and provides a summary.
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_api_keys():
    """Check which API keys are configured."""
    print("=" * 60)
    print("Checking API Key Configuration")
    print("=" * 60)
    
    keys = {
        "GOOGLE_API_KEY": "Google Gemini",
        "MISTRAL_API_KEY": "Mistral AI",
        "GROQ_API_KEY": "Groq",
    }
    
    configured = []
    missing = []
    
    for env_var, provider_name in keys.items():
        key = os.getenv(env_var)
        if key:
            print(f"✓ {provider_name}: {key[:10]}...{key[-4:]}")
            configured.append(provider_name)
        else:
            print(f"✗ {provider_name}: Not configured")
            missing.append(provider_name)
    
    print("=" * 60)
    
    if missing:
        print(f"\n⚠️  Missing API keys for: {', '.join(missing)}")
        print("\nGet API keys from:")
        if "Google Gemini" in missing:
            print("  • Google Gemini: https://ai.google.dev/")
        if "Mistral AI" in missing:
            print("  • Mistral AI: https://console.mistral.ai/")
        if "Groq" in missing:
            print("  • Groq: https://console.groq.com/")
        print("\nAdd them to your .env file")
    
    return configured, missing

def run_provider_test(provider_name, test_function):
    """Run a single provider test and capture result."""
    print(f"\n\n{'=' * 60}")
    print(f"Testing {provider_name}")
    print('=' * 60)
    
    try:
        success = test_function()
        return success
    except Exception as e:
        print(f"\n❌ Unexpected error in {provider_name} test:")
        print(f"   {type(e).__name__}: {str(e)}")
        return False

def main():
    """Run all provider tests."""
    print("\n" + "=" * 60)
    print("🚀 LLM Provider Connectivity Test Suite")
    print("   SCM-Cert-Bench - Multi-Provider Strategy (ADR-006)")
    print("=" * 60)
    
    # Check which keys are configured
    configured, missing = check_api_keys()
    
    if not configured:
        print("\n❌ No API keys configured. Please add them to .env")
        return 1
    
    print(f"\n📋 Will test {len(configured)} provider(s): {', '.join(configured)}")
    
    # Import test functions only for configured providers
    results = {}
    
    if "Google Gemini" in configured:
        from test_gemini import test_gemini
        results["Google Gemini"] = run_provider_test("Google Gemini", test_gemini)
    
    if "Mistral AI" in configured:
        from test_mistral import test_mistral
        results["Mistral AI"] = run_provider_test("Mistral AI", test_mistral)
    
    if "Groq" in configured:
        from test_groq import test_groq
        results["Groq"] = run_provider_test("Groq", test_groq)
    
    # Print summary
    print("\n\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = [name for name, result in results.items() if result]
    failed = [name for name, result in results.items() if not result]
    
    if passed:
        print(f"\n✅ Passed ({len(passed)}):")
        for provider in passed:
            print(f"   • {provider}")
    
    if failed:
        print(f"\n❌ Failed ({len(failed)}):")
        for provider in failed:
            print(f"   • {provider}")
    
    if missing:
        print(f"\n⏭️  Skipped ({len(missing)}):")
        for provider in missing:
            print(f"   • {provider} (no API key)")
    
    print("\n" + "=" * 60)
    
    if failed:
        print("\n⚠️  Some tests failed. Check the output above for details.")
        return 1
    elif not passed:
        print("\n⚠️  No tests were run. Configure API keys in .env")
        return 1
    else:
        print("\n🎉 All configured providers are working!")
        print("\nNext steps:")
        print("  1. Implement generation/llm_client.py with multi-provider support")
        print("  2. Update generation/pipeline.py to use the new client")
        print("  3. Run a small test batch (50 questions)")
        return 0

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️  Tests interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n\n❌ Fatal error: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
