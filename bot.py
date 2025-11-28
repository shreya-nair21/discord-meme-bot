import requests
import json
import discord
import os
from dotenv import load_dotenv
load_dotenv()  #load environment variables from .env file

def get_meme():
  try:
    response = requests.get('https://meme-api.com/gimme', timeout=5)
    response.raise_for_status() #raises HTTPError for bad responses
    json_data = json.loads(response.text)
    return json_data['url']
  except requests.exceptions.RequestException as e:
    print(f"Error fetching meme: {e}")

# interact with discord API
class MyClient(discord.Client):       
  async def on_ready(self):    #called when bot's login is successful
    print('Logged on as {0}!'.format(self.user))


  # responding to messages:

  async def on_message(self, message):
    if message.author == self.user: #avoid responding to itself
      return
  
    if message.content.startswith('$meme!'):
      meme_url = get_meme()

      if meme_url:
        embed = discord.Embed(title="Random Meme")
        embed.set_image(url=meme_url)
        await message.channel.send(embed=embed)
      else:
        await message.channel.send("Sorry, I couldn't fetch a meme at the moment.")


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(os.getenv('DISCORD_BOT_TOKEN'))





