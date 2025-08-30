#!/usr/bin/env python3
"""
🎀 Girls-Only Discord Bot 🎀
A comprehensive Discord bot for girls-only servers with 100 unique girly & NSFW roles,
verification, tickets, confessions, and interactive UI components.
"""

import discord
from discord import app_commands
from discord.ext import commands
from discord.ui import Button, View, Select
import os
import asyncio

# Bot configuration
intents = discord.Intents.default()
# Remove privileged intents to avoid permission issues
# intents.message_content = True  # Only needed for reading message content
# intents.members = True          # Only needed for member events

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
        
        # Force sync commands globally for better visibility
        try:
            synced = await self.tree.sync()
            print(f"✅ Synced {len(synced)} slash commands globally!")
        except Exception as e:
            print(f"❌ Failed to sync commands: {e}")

bot = MyBot()

# ----- 100 UNIQUE GIRLY & NSFW ROLES -----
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

# ----- AUTO WELCOME & ROLE ASSIGNMENT -----
@bot.event
async def on_member_join(member):
    """Welcome new members and give them unverified role."""
    # Give new members the "Unverified" role automatically
    unverified_role = discord.utils.get(member.guild.roles, name="Unverified")
    if unverified_role:
        try:
            await member.add_roles(unverified_role)
            print(f"✅ Gave {member.name} the Unverified role")
        except Exception as e:
            print(f"❌ Error giving Unverified role to {member.name}: {e}")
    
    # Send welcome message
    channel = discord.utils.get(member.guild.channels, name="👑welcome")
    if channel:
        embed = discord.Embed(
            title="💖 Welcome Gorgeous! 💖",
            description=f"Hi {member.mention}! 🎀\nWelcome to **{member.guild.name}** 🌸\n\n🆔 **To get verified:**\n• Read **#📜rules** carefully\n• Go to **#💅verification** and click the verification button\n• Upload your ID with sensitive info blurred out\n• Wait for staff approval\n\n✨ Once verified, you can grab roles in **#🎀roles** and explore all channels!\n\nEnjoy your stay, queen 👑",
            color=discord.Color.pink()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text="🔞 18+ verification required • Safe space for women only")
        try:
            await channel.send(embed=embed)
        except Exception as e:
            print(f"❌ Error sending welcome message: {e}")

# ----- VERIFICATION SYSTEM (WITH ID VERIFICATION) -----
@bot.tree.command(name="verifysetup", description="Set up the verification panel 🎀")
async def verifysetup(interaction: discord.Interaction):
    """Set up the verification system with ID verification."""
    embed = discord.Embed(
        title="💅 Age & Gender Verification Required",
        description="🔞 **This server is for 18+ women only!**\n\n📝 To get verified, you'll need to provide:\n• Government-issued photo ID showing your age (18+)\n• Any sensitive info must be blurred out\n• Staff will review and verify you manually\n\nClick below to start the verification process 👇",
        color=discord.Color.pink()
    )
    embed.set_footer(text="🔒 Your privacy is protected - sensitive info should be blurred")
    
    button = Button(label="Start Verification 🆔", style=discord.ButtonStyle.green)

    async def button_callback(btn_interaction: discord.Interaction):
        guild = btn_interaction.guild
        
        # Check if user already has a verification ticket
        existing_ticket = discord.utils.get(guild.channels, name=f"verify-{btn_interaction.user.name}")
        if existing_ticket:
            await btn_interaction.response.send_message(f"⚠️ You already have a verification ticket: {existing_ticket.mention}", ephemeral=True)
            return
        
        # Check if already verified
        verified_role = discord.utils.get(guild.roles, name="Verified")
        if verified_role and verified_role in btn_interaction.user.roles:
            await btn_interaction.response.send_message("✅ You are already verified!", ephemeral=True)
            return
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            btn_interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        
        # Add staff roles to verification ticket
        staff_roles = ["Staff", "Admin", "Moderator", "👑Staff", "👑Admin", "👑Mod"]
        for role_name in staff_roles:
            role = discord.utils.get(guild.roles, name=role_name)
            if role:
                overwrites[role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)
        
        category = discord.utils.get(guild.categories, name="🛠 Support")
        
        try:
            verify_channel = await guild.create_text_channel(
                f"verify-{btn_interaction.user.name}",
                overwrites=overwrites,
                category=category
            )
            
            # Create verification instructions embed
            verify_embed = discord.Embed(
                title="🆔 Verification Instructions",
                description=f"Hello {btn_interaction.user.mention}! 👋\n\n**To get verified, please provide:**\n\n📷 **Photo ID Requirements:**\n• Government-issued photo ID (driver's license, passport, etc.)\n• Must clearly show your age (18+ required)\n• Must show you're female\n\n🔒 **Privacy Protection:**\n• **BLUR OUT** your full name, address, ID numbers\n• **BLUR OUT** any sensitive information\n• Only age and gender need to be visible\n\n⏰ **Next Steps:**\n• Upload your blurred ID photo here\n• Staff will review within 24 hours\n• You'll get the Verified role once approved\n\n💖 Thank you for helping keep our community safe!",
                color=discord.Color.purple()
            )
            verify_embed.set_footer(text="🔐 Staff will delete this ticket after verification for your privacy")
            
            # Create approve/deny buttons for staff
            approve_button = Button(label="✅ Approve", style=discord.ButtonStyle.green)
            deny_button = Button(label="❌ Deny", style=discord.ButtonStyle.red)
            close_button = Button(label="🗑️ Close Ticket", style=discord.ButtonStyle.gray)
            
            async def approve_callback(approve_interaction: discord.Interaction):
                # Check if user has staff permissions
                if not approve_interaction.user.guild_permissions.manage_roles:
                    await approve_interaction.response.send_message("⚠️ Only staff can approve verifications.", ephemeral=True)
                    return
                
                verified_role = discord.utils.get(guild.roles, name="Verified")
                if verified_role:
                    try:
                        await btn_interaction.user.add_roles(verified_role)
                        await approve_interaction.response.send_message(f"✅ {btn_interaction.user.mention} has been verified by {approve_interaction.user.mention}! Welcome to the server! 💖")
                        
                        # Send welcome DM
                        try:
                            welcome_dm = discord.Embed(
                                title="🎀 Welcome to the Girls-Only Server! 🎀",
                                description="Congratulations! You've been verified! 💖\n\n✨ You now have access to all channels\n🎭 Don't forget to pick your roles in #🎀roles\n💬 Introduce yourself in #🌸introductions\n\nEnjoy your stay, queen! 👑",
                                color=discord.Color.pink()
                            )
                            await btn_interaction.user.send(embed=welcome_dm)
                        except:
                            pass  # If DM fails, that's okay
                            
                    except Exception as e:
                        await approve_interaction.response.send_message(f"❌ Error adding verified role: {e}")
                else:
                    await approve_interaction.response.send_message("⚠️ 'Verified' role not found. Please create it first.")
            
            async def deny_callback(deny_interaction: discord.Interaction):
                if not deny_interaction.user.guild_permissions.manage_roles:
                    await deny_interaction.response.send_message("⚠️ Only staff can deny verifications.", ephemeral=True)
                    return
                    
                await deny_interaction.response.send_message(f"❌ Verification denied by {deny_interaction.user.mention}. Please provide proper ID verification or contact staff if you have questions.")
            
            async def close_callback(close_interaction: discord.Interaction):
                if not close_interaction.user.guild_permissions.manage_channels:
                    await close_interaction.response.send_message("⚠️ Only staff can close verification tickets.", ephemeral=True)
                    return
                    
                await close_interaction.response.send_message("🗑️ Closing verification ticket in 5 seconds...")
                await asyncio.sleep(5)
                await verify_channel.delete()
            
            approve_button.callback = approve_callback
            deny_button.callback = deny_callback
            close_button.callback = close_callback
            
            staff_view = View(timeout=None)
            staff_view.add_item(approve_button)
            staff_view.add_item(deny_button)
            staff_view.add_item(close_button)
            
            await verify_channel.send(embed=verify_embed, view=staff_view)
            await btn_interaction.response.send_message(f"✅ Verification ticket created: {verify_channel.mention}\nPlease follow the instructions inside!", ephemeral=True)
            
        except Exception as e:
            await btn_interaction.response.send_message(f"❌ Error creating verification ticket: {e}", ephemeral=True)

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

@bot.tree.command(name="rolesetup", description="Set up the ultimate role selector with 100 roles 🎀")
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
    
    # First create essential verification roles
    essential_roles = [
        {"name": "Verified", "color": discord.Color.green(), "hoist": True, "reason": "Essential verification role"},
        {"name": "Unverified", "color": discord.Color.red(), "hoist": True, "reason": "Auto-assigned to new members"}
    ]
    
    for role_data in essential_roles:
        try:
            existing_role = discord.utils.get(guild.roles, name=role_data["name"])
            if existing_role:
                existing_roles.append(role_data["name"])
                continue
            
            await guild.create_role(
                name=role_data["name"],
                color=role_data["color"],
                hoist=role_data["hoist"],
                mentionable=True,
                reason=role_data["reason"]
            )
            created_roles.append(role_data["name"])
            await asyncio.sleep(0.2)
            
        except Exception as e:
            failed_roles.append(f"{role_data['name']}: {str(e)}")

    # Now create all the girly roles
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
        value=f"**Total Roles:** {len(ALL_ROLE_NAMES) + 2} (includes Verified/Unverified)\n**Created:** {len(created_roles)}\n**Existing:** {len(existing_roles)}\n**Failed:** {len(failed_roles)}\n\n🟢 **Verified** - For users who pass ID verification\n🔴 **Unverified** - Auto-assigned to new members",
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
        description="Admin tools for queens only 💅\n\n**Setup Commands:**\n• `/createchannels` - Create all girly channel structure\n• `/createroles` - Create all 100 girly & spicy roles\n• `/rules` - Post server rules in #📜rules\n• `/verifysetup` - Set up ID verification system\n• `/ticketsetup` - Set up ticket system\n• `/rolesetup` - Set up ultimate role selector\n\n**Other Commands:**\n• `/confess` - Test confession system\n• `/staffsetup` - This panel\n• `/serverinfo` - Server statistics\n\n**Auto Features:**\n• Welcome messages in #👑welcome\n• ID verification with tickets\n• Confession system\n• Ticket management\n• 100 unique role system",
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
@bot.tree.command(name="createchannels", description="Create all girly channel structure 🌸")
async def createchannels(interaction: discord.Interaction):
    """Create the complete girly channel structure."""
    # Check if user has admin permissions
    if not interaction.user.guild_permissions.manage_channels:
        await interaction.response.send_message("⚠️ You need 'Manage Channels' permission to use this command.", ephemeral=True)
        return
    
    await interaction.response.defer(ephemeral=True)
    
    guild = interaction.guild
    created_categories = []
    created_channels = []
    failed_items = []
    
    # Channel structure
    channel_structure = {
        "🌸 Entrance": [
            "👑welcome", "📜rules", "💅verification", "🎀roles", "📝announcements"
        ],
        "💖 Community": [
            "💬general-chat", "🌸introductions", "🎀selfies", "💅outfits", 
            "📸aesthetic-pics", "💌confessions", "🎶music-lounge", 
            "🍷late-night-chat", "🎨art-hobbies"
        ],
        "🔥 Fun": [
            "😂memes", "🎮gaming-corner", "🎤karaoke", "🎬movie-night", "💄beauty-tips"
        ],
        "🔞 NSFW": [
            "🔥spicy-chat", "🍑thirst-trap", "💋girls-secrets", "👠after-dark"
        ],
        "🛠 Support": [
            "🎟open-ticket", "📌staff-announcements", "👑staff-chat"
        ]
    }
    
    for category_name, channels in channel_structure.items():
        try:
            # Create category if it doesn't exist
            category = discord.utils.get(guild.categories, name=category_name)
            if not category:
                category = await guild.create_category(category_name)
                created_categories.append(category_name)
                await asyncio.sleep(0.2)  # Rate limit protection
            
            # Create channels in this category
            for channel_name in channels:
                existing_channel = discord.utils.get(guild.channels, name=channel_name)
                if not existing_channel:
                    # Set NSFW for adult channels
                    is_nsfw = "🔞" in category_name
                    await guild.create_text_channel(
                        channel_name, 
                        category=category,
                        nsfw=is_nsfw,
                        reason="Created by Girls-Only Discord Bot"
                    )
                    created_channels.append(channel_name)
                    await asyncio.sleep(0.2)  # Rate limit protection
                    
        except Exception as e:
            failed_items.append(f"{category_name}: {str(e)}")
    
    # Create summary embed
    embed = discord.Embed(
        title="🌸 Channel Creation Complete!",
        color=discord.Color.pink()
    )
    
    if created_categories:
        embed.add_field(
            name=f"📁 Categories Created ({len(created_categories)})",
            value=f"Created: {', '.join(created_categories)}",
            inline=False
        )
    
    if created_channels:
        embed.add_field(
            name=f"📝 Channels Created ({len(created_channels)})",
            value=f"Successfully created {len(created_channels)} new channels!",
            inline=False
        )
    
    if failed_items:
        embed.add_field(
            name=f"❌ Failed ({len(failed_items)})",
            value=f"{len(failed_items)} items failed to create. Check permissions.",
            inline=False
        )
    
    embed.add_field(
        name="✨ Next Steps",
        value="Use `/createroles` to create roles, then `/rolesetup` and `/verifysetup` to complete setup!",
        inline=False
    )
    
    await interaction.followup.send(embed=embed)

@bot.tree.command(name="rules", description="Post server rules in the rules channel 📜")
async def rules(interaction: discord.Interaction):
    """Post the server rules."""
    # Check if user has admin permissions
    if not interaction.user.guild_permissions.manage_guild:
        await interaction.response.send_message("⚠️ You need 'Manage Server' permission to use this command.", ephemeral=True)
        return
    
    rules_embed = discord.Embed(
        title="📜 Girls-Only Server Rules",
        description="**Welcome to our safe space for women! Please read and follow all rules.**",
        color=discord.Color.purple()
    )
    
    rules_text = """
**🔞 AGE & GENDER REQUIREMENTS:**
• Must be 18+ years old (ID verification required)
• Girls/women only - this is a safe space for females
• No exceptions - strict enforcement

**💬 BEHAVIOR & RESPECT:**
• Be respectful, kind, and supportive to all members
• No bullying, harassment, or toxic behavior
• No drama or stirring up conflicts
• Keep conversations positive and uplifting

**🚫 PROHIBITED CONTENT:**
• No spamming, trolling, or excessive caps
• No advertising or self-promotion without permission
• No sharing of personal information (doxxing)
• No sharing DMs or private conversations

**🔒 PRIVACY & SAFETY:**
• Respect everyone's privacy and boundaries
• Don't share photos or content from this server elsewhere
• What happens in girls-only stays in girls-only
• Report any concerning behavior to staff immediately

**🔞 NSFW GUIDELINES:**
• NSFW content only allowed in designated 🔞 channels
• All NSFW participants must be verified 18+
• Respect boundaries - consent is everything
• No sharing of personal intimate content

**👑 STAFF AUTHORITY:**
• Listen to and respect all staff members
• Staff decisions are final
• Use tickets for appeals or serious issues
• Don't argue with staff in public channels

**💖 COMMUNITY SPIRIT:**
• Spread love, not hate - keep it girly and positive
• Support and uplift your fellow queens
• Participate in community events and discussions
• Help maintain our welcoming atmosphere

**⚠️ CONSEQUENCES:**
• Rule violations may result in warnings, timeouts, or bans
• Serious violations (harassment, doxxing) = immediate ban
• Appeals can be made through staff tickets
"""

    rules_embed.add_field(name="🌸 Our Rules", value=rules_text, inline=False)
    rules_embed.set_footer(text="💖 By staying in this server, you agree to follow all rules. Last updated: Today")
    
    # Try to send to rules channel first, otherwise send to current channel
    rules_channel = discord.utils.get(interaction.guild.channels, name="📜rules")
    if rules_channel:
        try:
            await rules_channel.send(embed=rules_embed)
            await interaction.response.send_message(f"✅ Rules posted in {rules_channel.mention}!", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"❌ Could not post to {rules_channel.mention}: {e}", ephemeral=True)
    else:
        await interaction.response.send_message(embed=rules_embed)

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

# Run the bot
if __name__ == "__main__":
    token = os.getenv('DISCORD_BOT_TOKEN') or input("Enter your Discord bot token: ")
    if not token:
        print("❌ No Discord bot token provided!")
        exit(1)
    
    print("🎀 Starting Girls-Only Discord Bot...")
    try:
        bot.run(token)
    except discord.LoginFailure:
        print("❌ Invalid Discord bot token!")
    except Exception as e:
        print(f"❌ Error starting bot: {e}")

# -----------------------------
# 🎀 SERVER CHANNEL LAYOUT 🎀
# -----------------------------
"""
CATEGORIES + CHANNELS (all girly emojis)

🌸 Entrance
- 👑welcome
- 📜rules
- 💅verification
- 🎀roles
- 📝announcements

💖 Community
- 💬general-chat
- 🌸introductions
- 🎀selfies
- 💅outfits
- 📸aesthetic-pics
- 💌confessions
- 🎶music-lounge
- 🍷late-night-chat
- 🎨art-hobbies

🔥 Fun
- 😂memes
- 🎮gaming-corner
- 🎤karaoke
- 🎬movie-night
- 💄beauty-tips

🔞 NSFW (18+ only queens)
- 🔥spicy-chat
- 🍑thirst-trap
- 💋girls-secrets
- 👠after-dark

🛠 Support
- 🎟open-ticket
- 📌staff-announcements
- 👑staff-chat
"""

# -----------------------------
# 🎀 RULES (copy into 📜rules) 🎀
# -----------------------------
"""
📜 Server Rules:
1. 👩 Girls only! This is a safe space for women. No exceptions.
2. 🎀 Must be 18+. No minors allowed.
3. 💬 Be respectful, no bullying or harassment.
4. 🚫 No spamming, trolling, or drama.
5. 🔒 Privacy matters: no doxxing, sharing DMs, or leaking pics.
6. 🎨 NSFW allowed only in 🔞 channels.
7. 👑 Listen to staff at all times.
8. 💖 Spread love, not hate. Keep it girly and positive.
"""