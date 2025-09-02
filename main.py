from telegram import InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext
from dotenv import load_dotenv
from pprint import pprint
import os
import json


load_dotenv()

token = os.getenv("TOKEN")
updater = Updater(token=token)
with open('memory.json', 'r') as f:
    data = json.load(f)
print(data)
print(type(data))
count_like = 0
count_dislike = 0

users = []
users1 = []


def start(update, context):
    chat_id = update.message.chat.id
    text = "Shaxa071 botga xush kelibsiz!"
    like_button = InlineKeyboardButton(text=f"👍 {count_like}", callback_data="like")
    dislike_button = InlineKeyboardButton(
        text=f"👎 {count_dislike}", callback_data="dislike"
    )

    reply_markup = InlineKeyboardMarkup([[like_button, dislike_button]])
    context.bot.send_message(chat_id=chat_id, text=text, reply_markup=reply_markup)


def query_handler(update, context):
    query = update.callback_query
    user_id = query.from_user.id
    user=query.from_user
    frist_name = query.frist_name

    global count_like
    global count_dislike
    query.answer()
    shaxa = data["chat_id"].get(f"{chat_id}")
    if query.data == "like" and shaxa!="like":
        if user_id not in users:
            users.append(user_id)
            count_like += 1
        elif user_id in users:
            users.remove(user_id)
            count_like -= 1
        data["chat_id"][str(chat_id)]='like'

        if user_id in users1:
            users1.remove(user_id)
            count_dislike -= 1

    if query.data == "dislike":
        if user_id not in users1: # dislike ni bosmaganmi oldin
            users1.append(user_id)
            count_dislike += 1
        
        elif user_id in users1:
            users1.remove(user_id)
            count_dislike -= 1

        if user_id in users: # like ni bosganmi oldin 
            users.remove(user_id)
            count_like -= 1
        

    response_text = "kjbksdbksdf"
    chat_id = query.message.chat_id

    like_button = InlineKeyboardButton(text=f"👍 {count_like}", callback_data="like")
    dislike_button = InlineKeyboardButton(
        text=f"👎 {count_dislike}", callback_data="dislike"
    )

    reply_markup = InlineKeyboardMarkup([[like_button, dislike_button]])

    context.bot.edit_message_text(
        chat_id=chat_id,
        message_id=query.message.message_id,
        text=response_text,
        reply_markup=reply_markup,
    )


dispatcher = updater.dispatcher
dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(CallbackQueryHandler(query_handler))

updater.start_polling()
updater.idle()