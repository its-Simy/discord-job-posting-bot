import discord
import os
import dotenv

#This specifically just pulls the token key and puts it as the token vairable
env_path = dotenv.find_dotenv()
dotenv.load_dotenv(env_path)
token = os.getenv('DISCORD_BOT_TOKEN')



intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')
    
@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    
    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')
    


client.run(token)