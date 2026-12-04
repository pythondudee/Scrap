import discord
from discord import Intents
from discord.ext import commands
from discord import Member


TKN = "OTU3MTIxNzYzMTA2NTE2OTkz.G6CfVP.kicWIDq5Emx2qNkxrARrf-jHr35IWOoJl09Lck"
client = commands.Bot(command_prefix = "$crap", intents=Intents.default())





    

@client.event
async def on_ready(): 
  await client.change_presence(status=discord.Status.idle, activity=discord.Game("Test mode"))
  print("Hi dad")
  

  
#@client.command()
#async def ping(ctx, member: discord.Member):
#    ctx.send("pong")
#    print("hi")










#@client.event
#async def on_message(message):
#    authorname = str(message.author)
#    username= str(message.author).split('#')[0]
#    usermessage = str(message.content)
#    channel = (message.channel.name)
#    #channel2 = (message.channel.name)
#    print(f'{authorname}: {usermessage}  || ({channel})')
#    
    

  
    
      
        
          
              












client.run(TKN)



