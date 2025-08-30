"""
Web interface for managing the Girls-Only Discord Bot.
Provides a simple dashboard for monitoring and configuration.
"""

from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import os
import asyncio
import threading
import time

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.secret_key = os.getenv('FLASK_SECRET_KEY', 'girls-only-bot-secret-key-change-me')
    
    @app.route('/')
    def index():
        """Main dashboard page."""
        bot_token = os.getenv('DISCORD_BOT_TOKEN', '')
        return render_template('index.html', bot_configured=bool(bot_token))
    
    @app.route('/status')
    def bot_status():
        """Bot status page."""
        bot_token = os.getenv('DISCORD_BOT_TOKEN', '')
        status = {
            'configured': bool(bot_token),
            'token_preview': f"{bot_token[:10]}..." if bot_token else "Not configured"
        }
        return render_template('bot_status.html', status=status)
    
    @app.route('/api/status')
    def api_status():
        """API endpoint for bot status."""
        bot_token = os.getenv('DISCORD_BOT_TOKEN', '')
        return jsonify({
            'configured': bool(bot_token),
            'running': True,  # Web app is always running
            'features': [
                'Auto-welcome system',
                'Verification panel',
                'Ticket system',
                'Role selector',
                'Anonymous confessions',
                'Staff control panel'
            ]
        })
    
    @app.route('/setup')
    def setup_guide():
        """Setup guide page."""
        return render_template('setup_guide.html')
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return render_template('404.html'), 404
    
    return app
