#!/usr/bin/env python3
"""
Quick start script for SCM-Cert-Bench.

This script helps you get started with the benchmark by:
1. Validating the environment setup
2. Checking for required dependencies
3. Verifying benchmark files
4. Running a quick test
"""

import sys
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.13+"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major == 3 and version.minor >= 13:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (requires 3.13+)")
        return False


def check_venv():
    """Check if running in virtual environment"""
    print("\n🔍 Checking virtual environment...")
    in_venv = sys.prefix != sys.base_prefix
    if in_venv:
        print("   ✅ Virtual environment active")
        return True
    else:
        print("   ⚠️  Not in virtual environment")
        print("   Run: source venv/bin/activate")
        return False


def check_dependencies():
    """Check if key dependencies are installed"""
    print("\n🔍 Checking dependencies...")
    
    required_packages = [
        "pandas", "numpy", "jsonschema", "pytest", "requests"
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"   ✅ {package}")
        except ImportError:
            print(f"   ❌ {package}")
            missing.append(package)
    
    if missing:
        print(f"\n   Install missing packages:")
        print(f"   pip install {' '.join(missing)}")
        return False
    
    return True


def check_directory_structure():
    """Check if directory structure exists"""
    print("\n🔍 Checking directory structure...")
    
    required_dirs = [
        "data/benchmark",
        "data/knowledge_base",
        "generation/templates",
        "generation/shacl",
        "evaluation/llm_as_judge",
        "tests"
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"   ✅ {dir_path}/")
        else:
            print(f"   ❌ {dir_path}/")
            all_exist = False
    
    return all_exist


def check_env_file():
    """Check if .env file exists"""
    print("\n🔍 Checking configuration...")
    
    if Path(".env").exists():
        print("   ✅ .env file exists")
        print("   ⚠️  Make sure to add your API keys!")
        return True
    else:
        print("   ⚠️  .env file not found")
        print("   Copy .env.example to .env and add your API keys")
        return False


def main():
    """Run all checks"""
    print("=" * 60)
    print("SCM-Cert-Bench Quick Start")
    print("=" * 60)
    
    checks = [
        check_python_version(),
        check_venv(),
        check_directory_structure(),
        check_env_file(),
        check_dependencies(),
    ]
    
    print("\n" + "=" * 60)
    if all(checks):
        print("✅ All checks passed! You're ready to go!")
        print("\nNext steps:")
        print("  1. Add your API keys to .env")
        print("  2. Generate benchmark: python generation/pipeline.py")
        print("  3. Run evaluation: python evaluation/harness.py")
        print("  4. Run tests: pytest")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        sys.exit(1)
    print("=" * 60)


if __name__ == "__main__":
    main()
