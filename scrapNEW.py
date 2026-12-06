import discord
from discord.ext import commands
from discord import Member
import math
import asyncio  # Added for delays in singing

# Made by rafin / pythondudee / Gauss

# Replace 'YOUR_BOT_TOKEN_HERE' with your actual Discord bot token
TKN = 'OTU3MTIxNzYzMTA2NTE2OTkz.GsNTIG.rtU6YKlXGh5DOoP9QE4j12AIFDl9Ik28WWZBV4'

client = commands.Bot(command_prefix='.')

@client.event
async def on_ready():
    await client.change_presence(
        status=discord.Status.idle,
        activity=discord.Activity(
            type=discord.ActivityType.listening,
            name="to the cries of the unheard || $crap help"
        )
    )
    print("Hello world")

@client.event
async def on_message(message):
    authorname = str(message.author)
    username = str(message.author)
    usermessage = str(message.content)
    channel = message.channel.name
    print(f'{authorname}: {usermessage} ({channel})')

    if message.author == client.user:
        return

    # Process commands if using command_prefix (optional, but good practice)
    await client.process_commands(message)

    match usermessage.lower():
        case "":
            await message.channel.send('')
        case "bye":
            await message.channel.send('bye')
            return
        case msg if 'shopu' in msg or 'shopnil' in msg:
            await message.channel.send('ahh')
            return
        case msg if "gali de" in msg:
            await message.channel.send(
                'https://cdn.discordapp.com/attachments/617762936370495544/864726697655140403/blip.mp4'
            )
            return
        case msg if "wooo" in msg:
            await message.channel.send(
                'https://cdn.discordapp.com/attachments/694021759812370516/908193722599088138/scream.mp4'
            )
            return
        case msg if "🗿" in msg:
            await message.channel.send(
                'https://media.discordapp.net/attachments/964157475148431413/984758420680884244/Moai.mp4'
            )
            return
        case msg if msg in ("dead chat xd", "chat dead", "dead chat", "chat died", "chat kinda dead"):
            await message.channel.send(
                'https://media.discordapp.net/attachments/779265817405161494/957565359681077268/received_5027442227267832.mp4'
            )
            return
        case msg if 'ahh' in msg:
            await message.channel.send('kuhay ken shopnil')
            
        case msg if "scrap tor abba keda" in msg:
            await message.channel.send("<@914346140831461386> daddyyy omaigod hottie DADDYYY")
        case 'myid':
            await message.channel.send(f'{message.author.id}')
            return
        case msg if "😐" in msg.split():
            await message.channel.send(
                "https://media.discordapp.net/attachments/961591182855663646/984390904334925885/trim.90442341-F69B-4E06-A4BC-DFF1C5FC6C39.mov"
            )
            return
        case msg if "loveu" in msg:
            await message.channel.send(
                "https://media.discordapp.net/attachments/964157475148431413/984392697072734238/shared.jpg"
            )
            return
        case msg if 'i forgot' in msg or 'i forgor' in msg:
            await message.channel.send("💀")
            return
        case msg if msg.startswith("$crap ping"):
            try:
                msg_part = usermessage.lower().split("$crap ping")[-1].strip()
                parts = msg_part.split()
                if len(parts) >= 2:
                    user_id = parts[0]
                    content = ' '.join(parts[1:])
                    await message.channel.send(f"<@{user_id}> {content}")
                    await message.delete()
            except (IndexError, ValueError):
                await message.channel.send("Invalid ping command format.")
        case msg if msg.startswith("$crap say"):
            msg_part = usermessage.split("$crap say")[-1].strip()
            await message.channel.send(msg_part)
            await message.delete()
        case msg if msg.startswith("$crap _all"):
            msg_part = usermessage.split("$crap _all")[-1].strip()
            await message.channel.send(f"@here {msg_part}")
            await message.delete()
        case msg if "rafin" in msg:
            await message.add_reaction("🇷")
            await message.add_reaction("🇦")
            await message.add_reaction("🇫")
            await message.add_reaction("🇮")
            await message.add_reaction("🇳")
            await message.add_reaction("😎")
        case msg if msg.startswith("$crap math expo"):
            try:
                splitlist = usermessage.lower().split("$crap math expo")[-1].strip()
                msg_part = splitlist.replace("^", " ")
                parts = msg_part.split()
                if len(parts) >= 2:
                    numx = int(parts[0])
                    numy = int(parts[-1])
                    result = str(numx ** numy)[:3999]
                    await message.channel.send(result)
            except (ValueError, IndexError):
                await message.channel.send("Invalid math expo command format.")
        case "$crap help":
            help_text = (
                "```\nHello World!\n```\n"
                "I am under development and I was made from hobby.\n"
                "Some of my commands are:\n"
                "**All commands start with: $crap**\n"
                "- ping {userid} {msg}\n"
                "- _all {msg} `announces with @here tag`\n"
                "- say {msg}\n"
                "- purge {amount} `this includes your own message so you don't have to delete extras`\n"
                "**And some extras:**\n"
                "- math expo x^y\n"
                "- math sqrt x `square root`\n"
                "**Singing:** Say 'tumi ki janona' to start singing with the bot (you sing odd lines, bot sings even lines). Say 'stop' anytime to leave.\n"
                "Developer's note: I'll be adding more later"
            )
            await message.channel.send(help_text)
        case "tumi ki janona":
            lyrics = [
                "tumi ki janona",
                "tumi ki bujhona",
                "tomar duu chokhete",
                "ei hridoy gole... oh baby",
                "tomar e babri chuule",
                "cmake atke rekhe",
                "jaa e dekhao",
                "taa e dekhi",
                "tobuo duu gaale haat diye boli",
                "tauba, hay tauba baby",
                "cinemar moto tomake dekhi",
                "tauba, hay tauba baby",
                "shohena jatona shob e to tumi"
            ]
            await message.channel.send(lyrics[1])  # Bot replies with the first even line (index 1)
            current_index = 2  # Next user line
            while current_index < len(lyrics):
                def check(m):
                    return m.author == message.author and m.channel == message.channel
                try:
                    user_msg = await client.wait_for('message', check=check, timeout=30.0)
                    if user_msg.content.lower() == 'stop':
                        await message.channel.send("Singing stopped!")
                        break
                    elif user_msg.content.lower() == lyrics[current_index]:
                        # Correct, bot replies with the next even line
                        await message.channel.send(lyrics[current_index + 1])
                        current_index += 2
                    else:
                        await message.channel.send(f"Wrong line! The correct line is: {lyrics[current_index]}")
                        # Stay on the same index to retry
                except asyncio.TimeoutError:
                    await message.channel.send("Singing timed out. Say 'tumi ki janona' again to restart.")
                    break
            else:
                await message.channel.send("Song finished! 🎶")
        case msg if msg.startswith("$crap math sqrt "):
            try:
                msg_part = usermessage.lower().split("$crap math sqrt ")[-1].strip()
                num = math.sqrt(float(msg_part.split()[0]))
                result_str = str(num)
                if len(result_str) <= 1000:
                    await message.channel.send(f"The square root of {msg_part} is: {num}")
                else:
                    truncated = result_str[:1000]
                    await message.channel.send(f"||Only showing first 1000 characters:|| The square root of {msg_part} is: {truncated}")
            except (ValueError, IndexError):
                await message.channel.send("Invalid math sqrt command format.")
        case msg if msg.startswith("$crap purge"):
            try:
                splitlist = usermessage.lower().split("$crap purge")[-1].strip()
                # Improved parsing: assume the last part is the number
                parts = splitlist.split()
                if parts:
                    rnge = int(parts[-1])
                    await message.channel.purge(limit=rnge + 1)
                else:
                    await message.channel.send("Invalid purge command format.")
            except (ValueError, IndexError):
                await message.channel.send("Invalid purge command format.")
        # Commented out cases (uncomment if needed)
        # case msg if msg.startswith("$crap lower"):
        #     try:
        #         splitlist = usermessage.lower().split("$crap lower")[-1].strip()
        #         parts = splitlist.split()
        #         if parts:
        #             rnge = int(parts[-1])
        #             word = ' '.join(parts[:-1])
        #             for _ in range(rnge):
        #                 await message.channel.send(word)
        #     except (ValueError, IndexError):
        #         await message.channel.send("Invalid lower command format.")
        # case msg if msg.startswith("$crap upper"):
        #     try:
        #         splitlist = usermessage.upper().split("$CRAP UPPER")[-1].strip()
        #         parts = splitlist.split()
        #         if parts:
        #             rnge = int(parts[-1])
        #             word = ' '.join(parts[:-1])
        #             for _ in range(rnge):
        #                 await message.channel.send(word)
        #     except (ValueError, IndexError):
        #         await message.channel.send("Invalid upper command format.")
        # case msg if msg.startswith("$crap exact"):
        #     try:
        #         splitlist = usermessage.split("$crap exact")[-1].strip()
        #         parts = splitlist.split()
        #         if parts:
        #             rnge = int(parts[-1])
        #             word = ' '.join(parts[:-1])
        #             for _ in range(rnge):
        #                 await message.channel.send(word)
        #     except (ValueError, IndexError):
        #         await message.channel.send("Invalid exact command format.")

client.run(TKN)
