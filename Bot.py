import random
import time
import discord
round = True

# Zmienna intents przechowuje uprawnienia bota
intents = discord.Intents.default()
# Włączanie uprawnienia do czytania wiadomości
intents.message_content = True
# Tworzenie bota w zmiennej client i przekazanie mu uprawnień
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    elif message.content.startswith('/russianrulette'):
        first = random.randint(1,2)
        if first == 1:
            start = "U"
        elif first == 2:
            start = "bot"
        if start == "U":
            await message.channel.send('Karol Starts')
        elif start == "bot":
            await message.channel.send('Marcus Starts')
        time.sleep(1)
        await message.channel.send('Round 1 START')
        time.sleep(1)
        while round == True:
            x = random.randint(1,6)
            if x == 6 and start == 'U':
                await message.channel.send('BANG U lost round 1')
                break
            elif x == 6 and start == 'bot':
                await message.channel.send('BANG Bot lost round 1')
                break
            elif x != 6:
                if start == 'U':
                    currentTurn1 = 'bot'
                elif start == 'bot':
                    currentTurn1 = 'U'
                x = random.randint(1,5)
                if x == 5 and currentTurn1 == 'bot':
                    await message.channel.send('BANG bot lost round 2')
                    break
                elif x == 5 and currentTurn1 == 'U':
                    await message.channel.send('BANG U lost round 2')
                    break
                elif x != 5:
                    if currentTurn1 == 'bot':
                        currentTurn2 = 'U'
                    elif currentTurn1 == 'U':
                        currentTurn2 = 'bot'
                        x = random.randint(1,4)
                    if x == 4 and currentTurn2 == 'bot':
                        await message.channel.send('BANG bot lost round 3')
                        break
                    elif x == 4 and currentTurn2 == 'U':
                        await message.channel.send('BANG U lost round 3')
                        break
                    elif x != 4:
                        if currentTurn2 == 'bot':
                            currentTurn3 = 'U'
                        elif currentTurn2 == 'U':
                            currentTurn3 = 'bot'
                            x = random.randint(1,3)
                        if x == 3 and currentTurn3 == 'bot':
                            await message.channel.send('BANG bot lostround 4')
                            break
                        elif x == 3 and currentTurn3 == 'U':
                            await message.channel.send('BANG U lost round 4')
                            break
                        elif x != 3:
                            if currentTurn3 == 'bot':
                                currentTurn4 = 'U'
                            elif currentTurn3 == 'U':
                                currentTurn4 = 'bot'
                                x = random.randint(1,2)
                            if x == 2 and currentTurn4 == 'bot':
                                await message.channel.send('BANG bot lost round 5')
                                break
                            elif x == 2 and currentTurn4 == 'U':
                                await message.channel.send('BANG U lost round 5')
                                break
                            elif x != 2:
                                if currentTurn4 == 'bot':
                                    currentTurn5 = 'U'
                                elif currentTurn4 == 'U':
                                    currentTurn5 = 'bot'
                                    x = random.randint(1,1)
                                if x == 1 and currentTurn5 == 'bot':
                                    await message.channel.send('BANG bot lost round 6')
                                    break
                                elif x == 1 and currentTurn5 == 'U':
                                    await message.channel.send('BANG U lost round 6')
                                    break
client.run(token)
