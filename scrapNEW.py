import discord
from discord import Intents
from discord.ext import commands
from discord import Member


TKN = "OTU3MTIxNzYzMTA2NTE2OTkz.G6CfVP.kicWIDq5Emx2qNkxrARrf-jHr35IWOoJl09Lck"
client = commands.Bot(command_prefix = "$crap", intents=Intents.default())

@client.event
async def on_ready(): 
  await client.change_presence(status=discord.Status.idle, activity=discord.Activity(type = discord.ActivityType.listening, name = "ur mom moaning"))
  print("Scrap ONLINE")

client.run(TKN)