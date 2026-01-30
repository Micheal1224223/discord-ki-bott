import discord
import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

def frage_ki(text):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": f"Erkläre einfach auf Deutsch:\n{text}",
            "stream": False
        }
    )
    return response.json()["response"]

@client.event
async def on_ready():
    print("Bot online!")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!frage"):
        frage = message.content.replace("!frage", "")
        antwort = frage_ki(frage)
        await message.channel.send(antwort)

client.run(TOKEN)
