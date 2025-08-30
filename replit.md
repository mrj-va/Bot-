# Overview

The Girls-Only Discord Bot is a comprehensive Discord bot application designed specifically for girls-only servers. It provides essential community management features including automated welcome messages, user verification systems, role management, ticketing, confessions, and interactive UI components. The bot includes both a Discord bot component and a Flask web interface for monitoring and configuration.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Application Structure
The system follows a modular architecture with clear separation of concerns:
- **bot.py**: Core Discord bot functionality with event handlers and slash commands
- **web_app.py**: Flask web interface for bot management and monitoring
- **main.py**: Application entry point that orchestrates both web and bot components
- **config.py**: Centralized configuration management

## Frontend Architecture
- **Web Interface**: Flask-based dashboard using Bootstrap 5 for responsive design
- **Static Assets**: Custom CSS with pink/purple theme and JavaScript for interactive elements
- **Templates**: Jinja2 templates for status monitoring and configuration pages

## Bot Architecture
- **Discord.py Framework**: Uses discord.py with slash commands and UI components
- **Event-Driven Design**: Handles Discord events like member joins, message interactions
- **Interactive Components**: Buttons, selects, and views for user interaction
- **Command System**: Hybrid approach supporting both slash commands and traditional prefix commands

## Configuration Management
- **Environment Variables**: Bot token and Flask secret key stored as environment variables
- **Channel Layout**: Predefined server structure with categorized channels for different purposes
- **Modular Settings**: Centralized configuration class for easy customization

## Threading Model
- **Dual-Process Architecture**: Web app and Discord bot run concurrently using threading
- **Daemon Threads**: Web interface runs as a daemon thread to allow graceful bot shutdown
- **Async/Await**: Discord bot uses asyncio for handling concurrent operations

## Error Handling
- **Graceful Degradation**: Web interface continues running even if bot fails to start
- **Configuration Validation**: Checks for required environment variables before bot startup
- **User Feedback**: Clear status indicators and error messages in web interface

# External Dependencies

## Core Dependencies
- **Discord.py**: Primary library for Discord bot functionality and API integration
- **Flask**: Web framework for the management dashboard
- **Bootstrap 5**: Frontend CSS framework for responsive design
- **Font Awesome**: Icon library for UI elements

## Runtime Environment
- **Python 3.x**: Required runtime environment
- **Environment Variables**: DISCORD_BOT_TOKEN and FLASK_SECRET_KEY for configuration
- **Port 5000**: Default port for Flask web interface

## Discord API Integration
- **Bot Permissions**: Requires message content, member, and guild permissions
- **Slash Commands**: Uses Discord's application command system
- **Interactive Components**: Leverages Discord's button and select menu APIs

## No Database Dependencies
The current architecture operates without external database dependencies, storing state in memory and Discord's native systems.