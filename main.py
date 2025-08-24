import discord
from discord import app_commands
from discord.ext import commands
import random
import os
from keep_alive import keep_alive

keep_alive()


intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# Leaderboard memory
leaderboard = {}

# Random challenge list (fun + family-friendly)
challenges = [
    "🎮 Play your favorite game and share a funny screenshot!",
    "🎤 Sing a line from any song in VC or text it here!",
    "😂 Send the funniest meme you can find!",
    "🎨 Draw something random in Paint (or on paper) and share a pic!",
    "📸 Take a picture of your setup and share!",
    "🕹️ Tell us your top 3 all-time favorite games!",
    "📢 Make a random announcement in ALL CAPS for fun!",
    "🎬 Share your favorite movie/series recommendation!",
    "🎶 Post a YouTube link to the song you’re vibing with today!",
    "💡 Share one life tip or hack you know!",
]

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()  # Global sync
        print(f"✅ Synced {len(synced)} commands globally")
    except Exception as e:
        print(f"❌ Error syncing commands: {e}")
    print(f"🤖 {bot.user} is online!")

# /challenge command (random challenge)
@bot.tree.command(name="challenge", description="Get a random fun challenge")
async def challenge(interaction: discord.Interaction):
    challenge_text = random.choice(challenges)
    await interaction.response.send_message(f"🔥 Today's Challenge:\n{challenge_text}")

# /submit command
@bot.tree.command(name="submit", description="Submit your solution")
async def submit(interaction: discord.Interaction):
    user = interaction.user.name
    leaderboard[user] = leaderboard.get(user, 0) + 10
    await interaction.response.send_message(f"✅ {user}, your submission is recorded! (+10 points)")

# /leaderboard command
@bot.tree.command(name="leaderboard", description="See the leaderboard")
async def show_leaderboard(interaction: discord.Interaction):
    if not leaderboard:
        await interaction.response.send_message("📉 No submissions yet!")
        return

    sorted_lb = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)
    msg = "🏆 **Leaderboard** 🏆\n"
    for i, (user, points) in enumerate(sorted_lb, start=1):
        msg += f"{i}. {user} — {points} points\n"

    await interaction.response.send_message(msg)

# Run bot
bot.run(os.getenv("TOKEN"))
