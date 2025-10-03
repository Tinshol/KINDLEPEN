#!/usr/bin/env python3
"""
Debug script to test AI service functionality
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def debug_ai_service():
    """Debug AI service functionality"""
    print("🔍 Debugging AI Service")
    print("=" * 50)

    # Check environment variables
    api_key = os.getenv('OPENAI_API_KEY')
    print(f"API Key found: {bool(api_key)}")
    if api_key:
        print(f"API Key length: {len(api_key)}")
        print(f"API Key starts with: {api_key[:10]}...")

    model = os.getenv('OPENAI_MODEL', 'gpt-4')
    print(f"Model: {model}")

    try:
        from ai_service import ai_service
        print("✅ AI service imported successfully")

        # Test basic functionality
        print("\n🧪 Testing basic AI service methods...")

        # Test generate_content method
        test_prompt = "Write a short paragraph about dragons."
        print(f"Testing with prompt: '{test_prompt}'")

        try:
            result = ai_service.generate_content(test_prompt, max_tokens=100)
            print(f"✅ generate_content result length: {len(result)}")
            print(f"Result preview: {result[:200]}...")
        except Exception as e:
            print(f"❌ generate_content failed: {e}")

        # Test generate_chapter_content method
        try:
            chapter_result = ai_service.generate_chapter_content("Write about fantasy adventures", word_count=50)
            print(f"✅ generate_chapter_content result length: {len(chapter_result)}")
            print(f"Chapter result preview: {chapter_result[:200]}...")
        except Exception as e:
            print(f"❌ generate_chapter_content failed: {e}")

    except Exception as e:
        print(f"❌ AI service import failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_ai_service()
