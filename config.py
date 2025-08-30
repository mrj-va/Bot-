"""
Configuration settings for the Girls-Only Discord Bot.
"""

import os

class Config:
    """Base configuration class."""
    
    # Discord Bot Configuration
    DISCORD_BOT_TOKEN = os.getenv('DISCORD_BOT_TOKEN', '')
    
    # Flask Configuration
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'girls-only-bot-secret-key-change-me')
    
    # Bot Settings
    COMMAND_PREFIX = '!'
    BOT_DESCRIPTION = "🎀 Girls-Only Discord Bot - A comprehensive bot for girls-only servers"
    
    # Server Layout
    CHANNEL_LAYOUT = {
        "🌸 Entrance": [
            "👑welcome",
            "📜rules", 
            "💅verification",
            "🎀roles",
            "📝announcements"
        ],
        "💖 Community": [
            "💬general-chat",
            "🌸introductions",
            "🎀selfies",
            "💅outfits",
            "📸aesthetic-pics",
            "💌confessions",
            "🎶music-lounge",
            "🍷late-night-chat",
            "🎨art-hobbies"
        ],
        "🔥 Fun": [
            "😂memes",
            "🎮gaming-corner",
            "🎤karaoke",
            "🎬movie-night",
            "💄beauty-tips"
        ],
        "🔞 NSFW": [
            "🔥spicy-chat",
            "🍑thirst-trap",
            "💋girls-secrets",
            "👠after-dark"
        ],
        "🛠 Support": [
            "🎟open-ticket",
            "📌staff-announcements",
            "👑staff-chat"
        ]
    }
    
    # Server Rules
    SERVER_RULES = [
        "👩 Girls only! This is a safe space for women. No exceptions.",
        "🎀 Must be 18+. No minors allowed.",
        "💬 Be respectful, no bullying or harassment.",
        "🚫 No spamming, trolling, or drama.",
        "🔒 Privacy matters: no doxxing, sharing DMs, or leaking pics.",
        "🎨 NSFW allowed only in 🔞 channels.",
        "👑 Listen to staff at all times.",
        "💖 Spread love, not hate. Keep it girly and positive."
    ]
    
    # Required Roles (100 unique girly & NSFW roles)
    REQUIRED_ROLES = [
        "Verified",  # System role
        # Aesthetic Vibes (20)
        "💄 Glam Queen", "🌸 Soft Princess", "🔥 Fierce Baddie", "💅 Nail Art Goddess", 
        "👑 Royal Highness", "🦋 Butterfly Babe", "🌺 Flower Power", "✨ Sparkle Divine",
        "🎀 Ribbon Angel", "💖 Pink Perfection", "🍭 Candy Crush", "🧚‍♀️ Fairy Tale",
        "👸 Princess Vibes", "💎 Diamond Diva", "🌟 Star Goddess", "🦄 Unicorn Dreams",
        "🍑 Peach Perfect", "🌙 Moon Goddess", "☁️ Cloud Nine", "🌈 Rainbow Queen",
        # Personality Types (20)
        "😈 Mischievous Minx", "😇 Sweet Angel", "🎭 Drama Queen", "📚 Study Goddess",
        "🎶 Music Maven", "🎨 Artsy Soul", "🏃‍♀️ Fitness Babe", "🍷 Wine Connoisseur",
        "☕ Coffee Addict", "🌙 Night Owl", "🌅 Early Bird", "🎮 Gamer Girl",
        "📱 Social Media Queen", "💼 Boss Babe", "🛍️ Shopping Addict", "🧘‍♀️ Zen Goddess",
        "📖 Bookworm Beauty", "🎪 Fun & Flirty", "🕯️ Mysterious Aura", "💫 Dreamy Delight",
        # Fashion & Style (20)
        "👠 Stiletto Slayer", "👜 Handbag Hoarder", "💍 Jewelry Junkie", "🧥 Coat Collector",
        "👖 Denim Darling", "👙 Bikini Bombshell", "🩱 Swimsuit Siren", "🥿 Shoe Enthusiast",
        "🎽 Sporty Spice", "👘 Kimono Cutie", "🧣 Scarf Sensation", "🕶️ Sunglasses Diva",
        "💄 Lipstick Lover", "💋 Kiss Mark", "🌹 Rose Gold", "💜 Purple Passion",
        "🖤 Gothic Goddess", "🤍 Pure Elegance", "❤️ Red Hot", "💚 Emerald Empress",
        # Spicy Vibes (20)
        "🔥 Fire Starter", "💋 Kiss Collector", "😘 Flirt Master", "💃 Dance Floor Queen",
        "🍾 Champagne Bubble", "🌹 Rose Petal Bath", "💦 Shower Thoughts", "🛁 Bubble Bath Babe",
        "🍓 Strawberry Fields", "🍒 Cherry Pop", "🥵 Hot & Bothered", "😏 Smirk Queen",
        "💅 Tease Master", "🎭 Role Play Ready", "🌶️ Spice Girl", "🔥 Heat Wave",
        "💋 Lip Service", "👄 Mouth Watering", "😍 Eye Candy", "💕 Heart Breaker",
        # Adult Themes (20)
        "🍑 Bootylicious", "🍒 Sweet Temptation", "💦 Wet Dreams", "🌊 Ocean Waves",
        "🍓 Berry Naughty", "🍯 Honey Drip", "🔥 Burning Desire", "💋 Sinful Lips",
        "😈 Devil's Advocate", "👿 Wicked Ways", "🌹 Thorn & Rose", "💎 Precious Gem",
        "🍷 Intoxicating", "🌙 Midnight Mischief", "⭐ Shooting Star", "💫 Cosmic Pleasure",
        "🦋 Butterfly Effect", "🌺 Blooming Beauty", "🔮 Crystal Ball", "✨ Magic Touch"
    ]
