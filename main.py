#!/usr/bin/env python3
"""
Main entry point for the Girls-Only Discord Bot application.
This file starts both the web interface and the Discord bot.
"""

import os
import asyncio
import threading
import time
from web_app import create_app
from bot import start_bot

def run_web_app():
    """Run the Flask web application."""
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def run_bot():
    """Run the Discord bot."""
    asyncio.run(start_bot())

def main():
    """Main function to start both web app and bot."""
    print("🎀 Starting Girls-Only Discord Bot Application 🎀")
    
    # Check if bot token is provided
    bot_token = os.getenv('DISCORD_BOT_TOKEN', '')
    if not bot_token:
        print("⚠️ Warning: DISCORD_BOT_TOKEN environment variable not set!")
        print("💡 Please set your Discord bot token to start the bot.")
    
    # Start web application in a separate thread
    web_thread = threading.Thread(target=run_web_app, daemon=True)
    web_thread.start()
    
    print("🌐 Web interface started on http://0.0.0.0:5000")
    
    # Give web app time to start
    time.sleep(2)
    
    # Start Discord bot if token is available
    if bot_token:
        print("🤖 Starting Discord bot...")
        try:
            run_bot()
        except Exception as e:
            print(f"❌ Error starting bot: {e}")
            print("🌐 Web interface will continue running for configuration.")
    else:
        print("🌐 Only web interface is running. Configure bot token to start Discord bot.")
    
    # Keep the main thread alive to maintain web app
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n👋 Shutting down Girls-Only Discord Bot Application")

if __name__ == "__main__":
    main()
