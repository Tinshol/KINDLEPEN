#!/usr/bin/env python3
"""
Setup Script for Telegram Book Generator Bot
Helps users configure and run the Telegram bot
"""

import os
import sys

def check_dependencies():
    """Check if required packages are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import telegram
        print("✅ python-telegram-bot is installed")
    except ImportError:
        print("❌ python-telegram-bot not installed")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        os.system("pip install -r requirements.txt")
        print("✅ Dependencies installed successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_bot_token():
    """Guide user through bot token setup"""
    print("\n🤖 Telegram Bot Setup")
    print("=" * 50)
    
    print("\nTo create a Telegram bot:")
    print("1. Open Telegram and search for @BotFather")
    print("2. Send /newbot command")
    print("3. Follow the instructions to create your bot")
    print("4. Copy the API token you receive")
    print("5. Paste it in the telegram_bot.py file")
    
    token = input("\nPaste your bot token here (or press Enter to skip): ").strip()
    
    if token:
        # Update the bot token in telegram_bot.py
        try:
            with open('telegram_bot.py', 'r') as file:
                content = file.read()
            
            # Replace the placeholder token
            content = content.replace('BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"', f'BOT_TOKEN = "{token}"')
            
            with open('telegram_bot.py', 'w') as file:
                file.write(content)
            
            print("✅ Bot token configured successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Error configuring bot token: {e}")
            return False
    else:
        print("⚠️  Please remember to set your bot token in telegram_bot.py before running the bot")
        return True

def test_system():
    """Test if the system components work"""
    print("\n🧪 Testing system components...")
    
    tests_passed = 0
    total_tests = 4
    
    # Test 1: Check if core modules can be imported
    try:
        from content_strategy import get_content_strategy
        from metadata_analyzer import metadata_analyzer
        print("✅ Core modules imported successfully")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Core module import failed: {e}")
    
    # Test 2: Check content strategy
    try:
        strategy = get_content_strategy("fiction", "fantasy")
        if strategy and 'template' in strategy:
            print("✅ Content strategy working")
            tests_passed += 1
        else:
            print("❌ Content strategy test failed")
    except Exception as e:
        print(f"❌ Content strategy test failed: {e}")
    
    # Test 3: Check metadata analyzer
    try:
        analysis = metadata_analyzer.analyze_metadata(
            "Dragons of Eldoria", 
            "A magical adventure in a fantasy world"
        )
        if analysis and 'category' in analysis:
            print("✅ Metadata analyzer working")
            tests_passed += 1
        else:
            print("❌ Metadata analyzer test failed")
    except Exception as e:
        print(f"❌ Metadata analyzer test failed: {e}")
    
    # Test 4: Check file structure
    required_files = [
        'content_strategy.py',
        'metadata_analyzer.py', 
        'prompt_engine.py',
        'generators/fiction_generator.py',
        'generators/non_fiction_generator.py',
        'config/categories.json'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if not missing_files:
        print("✅ All required files present")
        tests_passed += 1
    else:
        print(f"❌ Missing files: {', '.join(missing_files)}")
    
    print(f"\n📊 System test results: {tests_passed}/{total_tests} tests passed")
    return tests_passed == total_tests

def main():
    """Main setup function"""
    print("📚 Intelligent Book Generator - Setup")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\nSome dependencies are missing. Would you like to install them?")
        choice = input("Install dependencies? (y/n): ").lower().strip()
        if choice == 'y':
            if not install_dependencies():
                print("❌ Setup failed: Could not install dependencies")
                return
        else:
            print("❌ Setup cancelled: Dependencies required")
            return
    
    # Setup bot token
    if not setup_bot_token():
        print("❌ Setup failed: Bot token configuration failed")
        return
    
    # Test system
    if not test_system():
        print("\n⚠️  Some tests failed. The system might not work correctly.")
        print("Please check the error messages above.")
    else:
        print("\n🎉 Setup completed successfully!")
    
    # Final instructions
    print("\n" + "=" * 50)
    print("🚀 Ready to run the bot!")
    print("\nTo start the Telegram bot:")
    print("1. Make sure your bot token is configured")
    print("2. Run: python telegram_bot.py")
    print("3. Open Telegram and find your bot")
    print("4. Send /start to begin creating books!")
    
    print("\n📖 For more information, see README.md")

if __name__ == "__main__":
    main()
