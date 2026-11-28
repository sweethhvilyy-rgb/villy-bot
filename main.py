import discord
import os

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Villy udah online sebagai {client.user}!')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    teks = message.content.lower()
    if teks == '!halo':
        await message.channel.send('Halo! Aku Villy, udah online nih! 🥳')
    elif teks == '!villy':
        await message.channel.send('Iya? Aku di sini! Ada apa?')
    elif 'villy' in teks:
        await message.channel.send('Kamu manggil aku ya?')

client.run(os.getenv('DISCORD_TOKEN'))
