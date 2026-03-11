import discord
from discord.ext import commands
import youtube_dl
import asyncio
import requests

TOKEN = "_Your_TOKEN_DISCORD"
PREFIX = "!"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# Queue untuk lagu
queue = asyncio.Queue()

@bot.event
async def on_ready():
    print(f"Bot {bot.user} siap!")

async def play_audio(ctx, url):
    try:
        # Download audio dari YouTube
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': 'song.mp3',
        }

        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        vc = await ctx.author.voice.channel.connect()
        vc.play(discord.FFmpegPCMAudio("song.mp3"), after=lambda e: print("Lagu selesai"))
    except Exception as e:
        await ctx.send(f"Error: {e}")

@bot.command()
async def play(ctx, *, url):
    """Memainkan lagu dari URL YouTube"""
    await play_audio(ctx, url)

@bot.command()
async def stop(ctx):
    """Menghentikan musik dan keluar dari voice channel"""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc:
        await vc.disconnect()

@bot.command()
async def pause(ctx):
    """Pause lagu"""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_playing():
        vc.pause()

@bot.command()
async def resume(ctx):
    """Resume lagu"""
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_paused():
        vc.resume()

bot.run(TOKEN)
