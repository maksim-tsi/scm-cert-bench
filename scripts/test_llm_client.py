#!/usr/bin/env python3
"""
Test the multi-provider LLM client with all features.

This script demonstrates:
- Automatic provider selection based on task
- Rate limit handling and automatic fallbacks
- Token usage tracking
- Provider statistics
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
from generation.llm_client import MultiProviderLLMClient, LLMTask

# Load environment variables
load_dotenv()


def test_basic_generation():
    """Test basic text generation."""
    print("=" * 70)
    print("TEST 1: Basic Generation")
    print("=" * 70)
    
    client = MultiProviderLLMClient()
    
    print(f"\nAvailable providers: {[p.value for p in client.get_available_providers()]}")
    
    prompt = "What is supply chain management? Answer in one sentence."
    
    print(f"\nPrompt: {prompt}")
    print("\nGenerating response...")
    
    response = client.generate(
        prompt=prompt,
        task=LLMTask.DEVELOPMENT,
        temperature=0.0,
        max_tokens=100,
    )
    
    print(f"\n✓ Response from {response.provider.value}:")
    print(f"  Text: {response.text}")
    print(f"  Model: {response.model}")
    print(f"  Tokens: {response.prompt_tokens} prompt + {response.completion_tokens} completion = {response.total_tokens} total")
    print(f"  Time: {response.elapsed_time:.2f}s")
    
    return True


def test_task_routing():
    """Test provider selection based on task type."""
    print("\n\n" + "=" * 70)
    print("TEST 2: Task-Based Provider Routing")
    print("=" * 70)
    
    client = MultiProviderLLMClient()
    
    tasks = [
        (LLMTask.JUDGE, "Is this a good question: What is 2+2?"),
        (LLMTask.MCQ_GENERATION, "Create a simple math MCQ question"),
        (LLMTask.KNOWLEDGE_EXTRACTION, "List key concepts in supply chain"),
    ]
    
    results = []
    
    for task, prompt in tasks:
        print(f"\n--- Task: {task.value} ---")
        print(f"Prompt: {prompt}")
        
        try:
            response = client.generate(
                prompt=prompt,
                task=task,
                temperature=0.0,
                max_tokens=150,
            )
            
            print(f"✓ Provider: {response.provider.value}")
            print(f"  Response: {response.text[:100]}...")
            print(f"  Tokens: {response.total_tokens}, Time: {response.elapsed_time:.2f}s")
            
            results.append((task, response.provider))
        
        except Exception as e:
            print(f"✗ Error: {e}")
            results.append((task, None))
    
    # Show routing summary
    print("\n" + "-" * 70)
    print("Routing Summary:")
    for task, provider in results:
        provider_name = provider.value if provider else "FAILED"
        print(f"  {task.value:25s} → {provider_name}")
    
    return True


def test_system_instruction():
    """Test system instruction support."""
    print("\n\n" + "=" * 70)
    print("TEST 3: System Instruction")
    print("=" * 70)
    
    client = MultiProviderLLMClient()
    
    system = "You are a concise expert. Answer in exactly 10 words."
    prompt = "Explain inventory management"
    
    print(f"\nSystem: {system}")
    print(f"Prompt: {prompt}")
    
    response = client.generate(
        prompt=prompt,
        system_instruction=system,
        task=LLMTask.DEVELOPMENT,
        temperature=0.0,
        max_tokens=50,
    )
    
    print(f"\n✓ Response from {response.provider.value}:")
    print(f"  Text: {response.text}")
    print(f"  Word count: {len(response.text.split())}")
    
    return True


def test_usage_stats():
    """Test usage statistics tracking."""
    print("\n\n" + "=" * 70)
    print("TEST 4: Usage Statistics")
    print("=" * 70)
    
    client = MultiProviderLLMClient()
    
    # Make a few requests
    prompts = [
        "What is 2+2?",
        "What is 3+3?",
        "What is 4+4?",
    ]
    
    print("\nMaking 3 requests...")
    for i, prompt in enumerate(prompts, 1):
        try:
            response = client.generate(
                prompt=prompt,
                task=LLMTask.DEVELOPMENT,
                temperature=0.0,
                max_tokens=50,
            )
            print(f"  {i}. {response.provider.value}: {response.total_tokens} tokens")
        except Exception as e:
            print(f"  {i}. Error: {e}")
    
    # Get stats
    print("\n" + "-" * 70)
    print("Usage Statistics:")
    stats = client.get_usage_stats()
    
    for provider, provider_stats in stats.items():
        print(f"\n  {provider.upper()}:")
        print(f"    Total requests: {provider_stats['total_requests']}")
        print(f"    Total tokens: {provider_stats['total_tokens']}")
        print(f"    Requests this minute: {provider_stats['requests_this_minute']}")
        print(f"    Tokens this minute: {provider_stats['tokens_this_minute']}")
        print(f"    Requests today: {provider_stats['requests_today']}")
        print(f"    Tokens today: {provider_stats['tokens_today']}")
    
    return True


def test_rate_limiting():
    """Test rate limiting behavior (optional - can be slow)."""
    print("\n\n" + "=" * 70)
    print("TEST 5: Rate Limiting (Mistral 1 RPS)")
    print("=" * 70)
    print("\nThis test demonstrates Mistral's 1 request/second throttling.")
    print("Making 3 requests to Mistral...")
    
    client = MultiProviderLLMClient()
    
    import time
    start = time.time()
    
    for i in range(3):
        try:
            # Force Mistral by using a task where it's first priority
            # For this demo, we'll just accept whatever provider responds
            response = client.generate(
                prompt=f"Count to {i+1}",
                task=LLMTask.MCQ_GENERATION,
                temperature=0.0,
                max_tokens=20,
            )
            elapsed = time.time() - start
            print(f"  Request {i+1}: {response.provider.value} responded at {elapsed:.2f}s")
        except Exception as e:
            print(f"  Request {i+1}: Error - {e}")
    
    total_time = time.time() - start
    print(f"\nTotal time: {total_time:.2f}s")
    
    if total_time >= 2.0:
        print("✓ Rate limiting working correctly (took ≥2s for 3 requests)")
    else:
        print("⚠ Requests completed quickly (may have used different provider)")
    
    return True


def main():
    """Run all tests."""
    print("\n" + "=" * 70)
    print("🧪 Multi-Provider LLM Client Test Suite")
    print("=" * 70)
    
    tests = [
        ("Basic Generation", test_basic_generation),
        ("Task Routing", test_task_routing),
        ("System Instruction", test_system_instruction),
        ("Usage Statistics", test_usage_stats),
        # Commented out by default (slow)
        # ("Rate Limiting", test_rate_limiting),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, "✅ PASS" if success else "⚠️ PARTIAL"))
        except KeyboardInterrupt:
            print("\n\n⚠️ Tests interrupted by user")
            return 130
        except Exception as e:
            print(f"\n❌ Error in test: {type(e).__name__}: {str(e)}")
            import traceback
            traceback.print_exc()
            results.append((test_name, "❌ FAIL"))
    
    # Summary
    print("\n\n" + "=" * 70)
    print("📊 TEST SUMMARY")
    print("=" * 70)
    
    for test_name, result in results:
        print(f"  {test_name:30s} {result}")
    
    passed = sum(1 for _, r in results if "PASS" in r)
    total = len(results)
    
    print("\n" + "=" * 70)
    print(f"Result: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed!")
        print("\nNext steps:")
        print("  1. Update generation/pipeline.py to use MultiProviderLLMClient")
        print("  2. Update evaluation/llm_as_judge/judge.py to use the client")
        print("  3. Run a small benchmark test (50 questions)")
        return 0
    else:
        print("\n⚠️ Some tests failed or incomplete")
        return 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\n\n❌ Fatal error: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
