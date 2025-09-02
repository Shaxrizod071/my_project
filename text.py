import os
from telegram import Bot
from pprint import pprint

from dotenv import load_dotenv

load_dotenv()

bot =Bot(token=os.getenv('TOKEN'))

updates = bot.get_updates()
for update in updates:
    pprint(update.to_dict())