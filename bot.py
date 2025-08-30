"""
🎀 Girls-Only Discord Bot 🎀
A comprehensive Discord bot for girls-only servers with verification, tickets, roles, confessions, and interactive UI components.
"""

import discord
from discord import app_commands
from discord.ext import commands
from discord.ui import Button, View, Select
import os
import asyncio

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)
        self.synced = False

    async def setup_hook(self):
        """Set up the bot and sync commands."""
        if not self.synced:
            try:
                await self.tree.sync()
                self.synced = True
                print("✅ Slash commands synced!")
            except Exception as e:
                print(f"❌ Failed to sync commands: {e}")

    async def on_ready(self):
        """Called when the bot is ready."""
        print(f"🎀 {self.user} has connected to Discord!")
        print(f"👑 Bot is in {len(self.guilds)} guilds")

bot = MyBot()

# ----- AUTO WELCOME -----
@bot.event
async def on_member_join(member):
    """Welcome new members to the server."""
    channel = discord.utils.get(member.guild.channels, name="👑welcome")
    if channel:
        embed = discord.Embed(
            title="💖 Welcome Gorgeous! 💖",
            description=f"Hi {member.mention}! 🎀\nWelcome to **{member.guild.name}** 🌸\n\n✨ Please read **#📜rules** & verify in **#💅verification** before chatting.\n🌸 Grab your roles in **#🎀roles** and start exploring!\n\nEnjoy your stay, queen 👑",
            color=discord.Color.pink()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        try:
            await channel.send(embed=embed)
        except Exception as e:
            print(f"❌ Error sending welcome message: {e}")

# ----- VERIFICATION -----
@bot.tree.command(name="verifysetup", description="Set up the verification panel 🎀")
async def verifysetup(interaction: discord.Interaction):
    """Set up the verification system."""
    embed = discord.Embed(
        title="💅 Verification Required",
        description="Click below to verify & unlock the server 🎀",
        color=discord.Color.pink()
    )
    button = Button(label="Verify ✅", style=discord.ButtonStyle.green)

    async def button_callback(btn_interaction: discord.Interaction):
        role = discord.utils.get(btn_interaction.guild.roles, name="Verified")
        if role:
            try:
                await btn_interaction.user.add_roles(role)
                await btn_interaction.response.send_message("🎀 Verified! Welcome queen 💖", ephemeral=True)
            except Exception as e:
                await btn_interaction.response.send_message(f"❌ Error adding role: {e}", ephemeral=True)
        else:
            await btn_interaction.response.send_message("⚠️ 'Verified' role not found. Please ask staff to create it.", ephemeral=True)

    button.callback = button_callback
    view = View(timeout=None)
    view.add_item(button)
    await interaction.response.send_message(embed=embed, view=view)

# ----- TICKETS -----
@bot.tree.command(name="ticketsetup", description="Set up the ticket panel 🎟")
async def ticketsetup(interaction: discord.Interaction):
    """Set up the ticket system."""
    embed = discord.Embed(
        title="🎟 Need Help?",
        description="Click below to open a private ticket 💌",
        color=discord.Color.purple()
    )
    button = Button(label="Open Ticket 🎀", style=discord.ButtonStyle.blurple)

    async def button_callback(btn_interaction: discord.Interaction):
        guild = btn_interaction.guild
        
        # Check if user already has a ticket
        existing_ticket = discord.utils.get(guild.channels, name=f"ticket-{btn_interaction.user.name}")
        if existing_ticket:
            await btn_interaction.response.send_message(f"⚠️ You already have a ticket: {existing_ticket.mention}", ephemeral=True)
            return
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            btn_interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        
        # Add staff roles to ticket if they exist
        staff_roles = ["Staff", "Admin", "Moderator", "👑Staff", "👑Admin", "👑Mod"]
        for role_name in staff_roles:
            role = discord.utils.get(guild.roles, name=role_name)
            if role:
                overwrites[role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
        
        category = discord.utils.get(guild.categories, name="🛠 Support")
        
        try:
            ticket_channel = await guild.create_text_channel(
                f"ticket-{btn_interaction.user.name}",
                overwrites=overwrites,
                category=category
            )
            
            # Create close ticket button
            close_button = Button(label="Close Ticket 🔒", style=discord.ButtonStyle.red)
            
            async def close_callback(close_interaction: discord.Interaction):
                await close_interaction.response.send_message("🗑️ Closing ticket in 5 seconds...", ephemeral=True)
                await asyncio.sleep(5)
                await ticket_channel.delete()
            
            close_button.callback = close_callback
            close_view = View(timeout=None)
            close_view.add_item(close_button)
            
            await ticket_channel.send(
                f"👩 Hello {btn_interaction.user.mention}, staff will assist you shortly 💖",
                view=close_view
            )
            await btn_interaction.response.send_message(f"✅ Ticket created: {ticket_channel.mention}", ephemeral=True)
            
        except Exception as e:
            await btn_interaction.response.send_message(f"❌ Error creating ticket: {e}", ephemeral=True)

    button.callback = button_callback
    view = View(timeout=None)
    view.add_item(button)
    await interaction.response.send_message(embed=embed, view=view)

# ----- COMPREHENSIVE ROLE SYSTEM -----

# Define all 100 unique girly and NSFW roles
ALL_ROLES = {
    "✨ Aesthetic Vibes": [
        "💄 Glam Queen", "🌸 Soft Princess", "🔥 Fierce Baddie", "💅 Nail Art Goddess", 
        "👑 Royal Highness", "🦋 Butterfly Babe", "🌺 Flower Power", "✨ Sparkle Divine",
        "🎀 Ribbon Angel", "💖 Pink Perfection", "🍭 Candy Crush", "🧚‍♀️ Fairy Tale",
        "👸 Princess Vibes", "💎 Diamond Diva", "🌟 Star Goddess", "🦄 Unicorn Dreams",
        "🍑 Peach Perfect", "🌙 Moon Goddess", "☁️ Cloud Nine", "🌈 Rainbow Queen"
    ],
    "💕 Personality Types": [
        "😈 Mischievous Minx", "😇 Sweet Angel", "🎭 Drama Queen", "📚 Study Goddess",
        "🎶 Music Maven", "🎨 Artsy Soul", "🏃‍♀️ Fitness Babe", "🍷 Wine Connoisseur",
        "☕ Coffee Addict", "🌙 Night Owl", "🌅 Early Bird", "🎮 Gamer Girl",
        "📱 Social Media Queen", "💼 Boss Babe", "🛍️ Shopping Addict", "🧘‍♀️ Zen Goddess",
        "📖 Bookworm Beauty", "🎪 Fun & Flirty", "🕯️ Mysterious Aura", "💫 Dreamy Delight"
    ],
    "👗 Fashion & Style": [
        "👠 Stiletto Slayer", "👜 Handbag Hoarder", "💍 Jewelry Junkie", "🧥 Coat Collector",
        "👖 Denim Darling", "👙 Bikini Bombshell", "🩱 Swimsuit Siren", "🥿 Shoe Enthusiast",
        "🎽 Sporty Spice", "👘 Kimono Cutie", "🧣 Scarf Sensation", "🕶️ Sunglasses Diva",
        "💄 Lipstick Lover", "💋 Kiss Mark", "🌹 Rose Gold", "💜 Purple Passion",
        "🖤 Gothic Goddess", "🤍 Pure Elegance", "❤️ Red Hot", "💚 Emerald Empress"
    ],
    "🌶️ Spicy Vibes": [
        "🔥 Fire Starter", "💋 Kiss Collector", "😘 Flirt Master", "💃 Dance Floor Queen",
        "🍾 Champagne Bubble", "🌹 Rose Petal Bath", "💦 Shower Thoughts", "🛁 Bubble Bath Babe",
        "🍓 Strawberry Fields", "🍒 Cherry Pop", "🥵 Hot & Bothered", "😏 Smirk Queen",
        "💅 Tease Master", "🎭 Role Play Ready", "🌶️ Spice Girl", "🔥 Heat Wave",
        "💋 Lip Service", "👄 Mouth Watering", "😍 Eye Candy", "💕 Heart Breaker"
    ],
    "🔞 Adult Themes": [
        "🍑 Bootylicious", "🍒 Sweet Temptation", "💦 Wet Dreams", "🌊 Ocean Waves",
        "🍓 Berry Naughty", "🍯 Honey Drip", "🔥 Burning Desire", "💋 Sinful Lips",
        "😈 Devil's Advocate", "👿 Wicked Ways", "🌹 Thorn & Rose", "💎 Precious Gem",
        "🍷 Intoxicating", "🌙 Midnight Mischief", "⭐ Shooting Star", "💫 Cosmic Pleasure",
        "🦋 Butterfly Effect", "🌺 Blooming Beauty", "🔮 Crystal Ball", "✨ Magic Touch"
    ]
}

# Flatten all roles for easy reference
ALL_ROLE_NAMES = [role for category in ALL_ROLES.values() for role in category]

class RoleSelectionView(View):
    def __init__(self):
        super().__init__(timeout=None)
        
        # Create category selects
        for category, roles in ALL_ROLES.items():
            select = Select(
                placeholder=f"Choose from {category}",
                options=[
                    discord.SelectOption(
                        label=role, 
                        value=role,
                        description=f"From {category} collection"
                    ) for role in roles[:25]  # Discord limit is 25 options per select
                ],
                max_values=min(len(roles), 25),
                custom_id=f"role_select_{category.replace(' ', '_').replace('✨', '').replace('💕', '').replace('👗', '').replace('🌶️', '').replace('🔞', '')}"
            )
            self.add_item(select)
    
    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        return True

@bot.tree.command(name="rolesetup", description="Set up the comprehensive role selector 🎀")
async def rolesetup(interaction: discord.Interaction):
    """Set up the comprehensive role selection system with 100 unique roles."""
    embed = discord.Embed(
        title="🎀 Ultimate Role Collection 🎀",
        description="Choose from 100 unique girly & spicy roles! 💋\n\n**Categories Available:**\n✨ Aesthetic Vibes (20 roles)\n💕 Personality Types (20 roles)\n👗 Fashion & Style (20 roles)\n🌶️ Spicy Vibes (20 roles)\n🔞 Adult Themes (20 roles)\n\nSelect from any category below! 👇",
        color=discord.Color.magenta()
    )
    embed.set_footer(text="💖 Mix and match to create your perfect vibe! Toggle roles on/off by selecting again.")
    
    view = RoleSelectionView()
    
    # Add callback for each select menu
    for item in view.children:
        if isinstance(item, Select):
            async def select_callback(select_interaction: discord.Interaction):
                added_roles = []
                removed_roles = []
                failed_roles = []
                
                for role_name in select_interaction.data['values']:
                    chosen_role = discord.utils.get(select_interaction.guild.roles, name=role_name)
                    if chosen_role:
                        try:
                            if chosen_role not in select_interaction.user.roles:
                                await select_interaction.user.add_roles(chosen_role)
                                added_roles.append(role_name)
                            else:
                                await select_interaction.user.remove_roles(chosen_role)
                                removed_roles.append(role_name)
                        except Exception as e:
                            failed_roles.append(role_name)
                    else:
                        failed_roles.append(role_name)
                
                response_parts = []
                if added_roles:
                    response_parts.append(f"✅ **Added:** {', '.join(added_roles)}")
                if removed_roles:
                    response_parts.append(f"➖ **Removed:** {', '.join(removed_roles)}")
                if failed_roles:
                    response_parts.append(f"⚠️ **Not Found:** {', '.join(failed_roles)} (Ask staff to create them)")
                
                response_text = "\n".join(response_parts) if response_parts else "⚠️ No changes made."
                
                embed_response = discord.Embed(
                    title="🎀 Role Update Complete!",
                    description=response_text,
                    color=discord.Color.pink()
                )
                
                await select_interaction.response.send_message(embed=embed_response, ephemeral=True)
            
            item.callback = select_callback
    
    await interaction.response.send_message(embed=embed, view=view)

@bot.tree.command(name="createroles", description="Create all 100 girly & spicy roles 👑")
async def createroles(interaction: discord.Interaction):
    """Create all 100 unique roles for the server."""
    # Check if user has admin permissions
    if not interaction.user.guild_permissions.manage_roles:
        await interaction.response.send_message("⚠️ You need 'Manage Roles' permission to use this command.", ephemeral=True)
        return
    
    await interaction.response.defer(ephemeral=True)
    
    guild = interaction.guild
    created_roles = []
    existing_roles = []
    failed_roles = []
    
    # Color palette for roles
    colors = [
        discord.Color.pink(), discord.Color.magenta(), discord.Color.purple(),
        discord.Color.red(), discord.Color.orange(), discord.Color.gold(),
        discord.Color.green(), discord.Color.blue(), discord.Color.teal(),
        discord.Color.dark_purple(), discord.Color.dark_red(), discord.Color.dark_orange()
    ]
    
    for i, role_name in enumerate(ALL_ROLE_NAMES):
        try:
            # Check if role already exists
            existing_role = discord.utils.get(guild.roles, name=role_name)
            if existing_role:
                existing_roles.append(role_name)
                continue
            
            # Create role with rotating colors
            color = colors[i % len(colors)]
            await guild.create_role(
                name=role_name,
                color=color,
                hoist=False,
                mentionable=True,
                reason="Created by Girls-Only Discord Bot"
            )
            created_roles.append(role_name)
            
            # Add small delay to avoid rate limits
            await asyncio.sleep(0.1)
            
        except Exception as e:
            failed_roles.append(f"{role_name}: {str(e)}")
    
    # Create summary embed
    embed = discord.Embed(
        title="🎭 Role Creation Complete!",
        color=discord.Color.gold()
    )
    
    if created_roles:
        embed.add_field(
            name=f"✅ Created ({len(created_roles)} roles)",
            value=f"Successfully created {len(created_roles)} new roles!",
            inline=False
        )
    
    if existing_roles:
        embed.add_field(
            name=f"ℹ️ Already Existed ({len(existing_roles)} roles)",
            value=f"{len(existing_roles)} roles were already present.",
            inline=False
        )
    
    if failed_roles:
        embed.add_field(
            name=f"❌ Failed ({len(failed_roles)} roles)",
            value=f"{len(failed_roles)} roles failed to create. Check permissions.",
            inline=False
        )
    
    embed.add_field(
        name="📊 Summary",
        value=f"**Total Roles:** {len(ALL_ROLE_NAMES)}\n**Created:** {len(created_roles)}\n**Existing:** {len(existing_roles)}\n**Failed:** {len(failed_roles)}",
        inline=False
    )
    
    embed.set_footer(text="💖 Use /rolesetup to let users choose their roles!")
    
    await interaction.followup.send(embed=embed)

# ----- CONFESSIONS -----
@bot.tree.command(name="confess", description="Send an anonymous confession 💌")
async def confess(interaction: discord.Interaction, message: str):
    """Send an anonymous confession."""
    confession_channel = discord.utils.get(interaction.guild.channels, name="💌confessions")
    if confession_channel:
        # Check message length
        if len(message) > 1900:
            await interaction.response.send_message("⚠️ Confession too long! Please keep it under 1900 characters.", ephemeral=True)
            return
            
        embed = discord.Embed(
            title="💌 Anonymous Confession",
            description=message,
            color=discord.Color.red()
        )
        embed.set_footer(text="💖 Stay safe queens, all confessions are anonymous")
        
        try:
            await confession_channel.send(embed=embed)
            await interaction.response.send_message("✅ Your confession has been posted anonymously 💖", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"❌ Error posting confession: {e}", ephemeral=True)
    else:
        await interaction.response.send_message("⚠️ '#💌confessions' channel not found. Ask staff to create it.", ephemeral=True)

# ----- STAFF PANEL -----
@bot.tree.command(name="staffsetup", description="Set up the staff control panel 👑")
async def staffsetup(interaction: discord.Interaction):
    """Set up the staff control panel."""
    # Check if user has staff permissions
    if not interaction.user.guild_permissions.manage_guild:
        await interaction.response.send_message("⚠️ You need 'Manage Server' permission to use this command.", ephemeral=True)
        return
        
    embed = discord.Embed(
        title="👑 Staff Panel",
        description="Admin tools for queens only 💅\n\n**Available Commands:**\n• `/verifysetup` - Set up verification\n• `/ticketsetup` - Set up tickets\n• `/rolesetup` - Set up ultimate role selector (100 roles)\n• `/createroles` - Create all 100 girly & spicy roles\n• `/confess` - Test confession system\n• `/staffsetup` - This panel\n• `/serverinfo` - Server statistics\n\n**Auto Features:**\n• Welcome messages in #👑welcome\n• Confession system\n• Ticket management\n• Comprehensive role system",
        color=discord.Color.gold()
    )
    embed.add_field(
        name="📋 Required Channels",
        value="• #👑welcome\n• #💅verification\n• #🎀roles\n• #💌confessions",
        inline=True
    )
    embed.add_field(
        name="🎭 Ultimate Role System",
        value="**100 Unique Roles:**\n• ✨ Aesthetic Vibes (20)\n• 💕 Personality Types (20)\n• 👗 Fashion & Style (20)\n• 🌶️ Spicy Vibes (20)\n• 🔞 Adult Themes (20)\n\nUse `/createroles` to create all!",
        inline=True
    )
    embed.add_field(
        name="📁 Required Category",
        value="• 🛠 Support (for tickets)",
        inline=False
    )
    
    await interaction.response.send_message(embed=embed, ephemeral=True)

# ----- SERVER INFO -----
@bot.tree.command(name="serverinfo", description="Get server information 📊")
async def serverinfo(interaction: discord.Interaction):
    """Display server information."""
    guild = interaction.guild
    embed = discord.Embed(
        title=f"📊 {guild.name} Server Info",
        color=discord.Color.pink()
    )
    embed.add_field(name="👥 Members", value=guild.member_count, inline=True)
    embed.add_field(name="📝 Channels", value=len(guild.channels), inline=True)
    embed.add_field(name="🎭 Roles", value=len(guild.roles), inline=True)
    embed.add_field(name="📅 Created", value=guild.created_at.strftime("%B %d, %Y"), inline=True)
    embed.add_field(name="👑 Owner", value=guild.owner.mention if guild.owner else "Unknown", inline=True)
    embed.add_field(name="🔞 Verification", value=guild.verification_level.name.title(), inline=True)
    
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
        
    await interaction.response.send_message(embed=embed, ephemeral=True)

# Error handler
@bot.event
async def on_app_command_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    """Handle application command errors."""
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("⚠️ You don't have permission to use this command.", ephemeral=True)
    elif isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send_message(f"⏰ Command on cooldown. Try again in {error.retry_after:.2f} seconds.", ephemeral=True)
    else:
        print(f"❌ Unexpected error: {error}")
        if not interaction.response.is_done():
            await interaction.response.send_message("❌ An unexpected error occurred.", ephemeral=True)

async def start_bot():
    """Start the Discord bot."""
    token = os.getenv('DISCORD_BOT_TOKEN', '')
    if not token:
        print("❌ No Discord bot token found in environment variables!")
        print("💡 Please set DISCORD_BOT_TOKEN environment variable.")
        return
    
    try:
        await bot.start(token)
    except discord.LoginFailure:
        print("❌ Invalid Discord bot token!")
    except Exception as e:
        print(f"❌ Error starting bot: {e}")
