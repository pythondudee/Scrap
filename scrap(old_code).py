import discord
from discord.ext import commands
from discord import Member
import math
#made by  rafin / pythondudee / Gauss



TKN = "deez moment"

client = commands.Bot(command_prefix = ("."))


@client.event
async def on_ready(): 
  await client.change_presence(status=discord.Status.idle, activity=discord.Activity(type = discord.ActivityType.listening, name = "to the cries of the unheard || $crap help"))
  print("Hello world")
  

#experimental command doesn't work






@client.event
async def on_message(message):
    authorname = str(message.author)
    username= str(message.author).split('#')[0]
    usermessage = str(message.content)
    channel = (message.channel.name)
    #channel2 = (message.channel.name)
    print(f'{authorname}: {usermessage}({channel})')
 
    
    
    
    if message.author == client.user:
    	return

    if usermessage.lower() == "":
        	await message.channel.send(f'')
        
    elif usermessage.lower() == "bye":
        await message.channel.send(f'ok')
        return
    elif  "💢" in usermessage.lower():
        await message.channel.send(
            f'https://cdn.discordapp.com/attachments/617762936370495544/864726697655140403/blip.mp4'
        )
        return
    elif "wooo" in usermessage.lower():
        await message.channel.send(
            f'https://cdn.discordapp.com/attachments/694021759812370516/908193722599088138/scream.mp4'
        )
        return
    elif "🗿" in usermessage.lower():
        await message.channel.send(
            f'https://media.discordapp.net/attachments/964157475148431413/984758420680884244/Moai.mp4'
        )
        return

    elif usermessage.lower() == "dead chat xd" or usermessage.lower() == "chat dead" or usermessage.lower() == "dead chat" or usermessage.lower() == "chat died"or usermessage.lower() == "chat kinda dead":
        await message.channel.send(
            f'https://media.discordapp.net/attachments/779265817405161494/957565359681077268/received_5027442227267832.mp4'
        )
        return
 
    elif usermessage.lower() == "scrap dev":
      await message.channel.send(f"914346140831461386") 
    elif usermessage.lower() == 'myid':
      await message.channel.send(f'{message.author.id}')
      return
    elif  "😐" in usermessage.lower().split() :
       await message.channel.send(f"https://media.discordapp.net/attachments/961591182855663646/984390904334925885/trim.90442341-F69B-4E06-A4BC-DFF1C5FC6C39.mov")
       return
    elif "😘" in usermessage.lower() :
       await message.channel.send(f"https://media.discordapp.net/attachments/964157475148431413/984392697072734238/shared.jpg") 
       return
    


    elif usermessage.lower().startswith("$crap ping"):
    	  msg= usermessage.lower().split("$crap ping")[-1]
    	  id = msg.split()[0]
    	  content = msg.split()[-1]
    	  await message.channel.send(f"<@{id}> {content}")
    	  await message.delete()
   
   
    elif usermessage.lower().startswith("$crap say"):	  
      msg = usermessage.split("$crap say")[-1]
      
      await message.channel.send(f"{msg}")
      await message.delete()
          
    
    elif usermessage.lower().startswith("$crap _all"):
    	msg = usermessage.split("$crap _all")[-1]
    	
    	await message.channel.send(f"@here {msg}")
    	await message.delete()
    elif "rafin" in usermessage.lower():
     
# or '\U0001f44d' or '👍'
     await message.add_reaction("🇷")
     await message.add_reaction("🇦")
     await message.add_reaction("🇫")
     await message.add_reaction("🇮")
     await message.add_reaction("🇳")
     await message.add_reaction("😎")    
   
    
    elif usermessage.lower().startswith("$crap math expo"):
    	splitlist = usermessage.lower().split("$crap math expo")[-1]
    	msg = splitlist.replace("^", " ")
    	numx=int(msg.split()[0])
    	numy=int(msg.split()[-1])
    	
    	await message.channel.send (str(numx**numy)[:3999])
    	
    elif usermessage.lower() == "$crap help":
     	  await message.channel.send("```\n Hello World!\n```\n I am under development and I was made from hobby.\n Some of my commands are: \n **all commands start with : $crap**\n ping {userid} {msg} \n _all {msg} `announces with @here tag`\n say {msg}\n purge {amount} `this includes your own message so you dont have to delete extras`\n **And some extras:**\n math expo x^y \n math sqrt x `square root`\n Developer\'s note: I\'ll be adding more later")
    elif usermessage.lower().startswith("$crap math sqrt ") :
     msg = usermessage.lower().split("$crap math sqrt ")[-1]
      
     num= math.sqrt(int(msg.split()[0]))
     if len(list(str(num))) <= 1000:
       await message.channel.send(f"The square root of {msg} is: {num}")
     else:
        numnot = str(num[:1000])
        num = int(numnot)
        await message.channel.send(f"||Only showing first 1000 numbers:|| The square root of {msg} is: {num}")
       
     
       
    
   

      
     
        
      
      

    elif usermessage.lower().startswith("$crap purge"):
	      
      splitlist = usermessage.lower().split("$crap purge")[-1]
      reverse = splitlist[::-1]
      rnge = int(reverse[0:3:1][::-1])
      range_str = str(rnge)
      word = splitlist.replace(range_str, "")
  
      
      await message.channel.purge(limit = rnge+1)
        
        
        
        #######secret nuclear launch codes [TOP SECRET] [CLASSIFIED]
    #elif usermessage.lower().startswith("$crap lower"):
#      
#      splitlist = usermessage.lower().split("$crap lower")[-1]
#      reverse = splitlist[::-1]
#      rnge = int(reverse[0:3:1][::-1])
#      range_str = str(rnge)
#      word = splitlist.replace(range_str, "")
#  
#      for i in range(rnge):
#        await message.channel.send(word)
#    
#    
#  
#    
#      
#    elif usermessage.lower().startswith("$crap upper"):
#      splitlist = usermessage.upper().   split("$CRAP UPPER")[-1]
#      reverse = splitlist[::-1]
#      rnge = int(reverse[0:3:1][::-1])
#      range_str = str(rnge)
#      word = splitlist.replace(range_str, "")
#      for i in range(rnge):
#    	  await message.channel.send(word)
#   
#    
#     
#      
       
 #   elif usermessage.lower().startswith("$crap exact"):
#      splitlist = usermessage.split("$crap exact")[-1]
#      reverse = splitlist[::-1]
#      rnge = int(reverse[0:3:1][::-1])
#      range_str = str(rnge)
#      word = splitlist.replace(range_str, "")
#      
#      for i in range(rnge):
#        await message.channel.send(word)
#      
    		
   
client.run(TKN)