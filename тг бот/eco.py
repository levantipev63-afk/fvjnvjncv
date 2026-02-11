import telebot
from config import TOKEN
from logic import gen_pass
import random,time,threading
import os

# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot("8247085609:AAFLsUWWrzHImEsX3OS8ER939FbXmT5p7FM")
it_memes = os.listdir("./sliva/it")

#база данных эко-альтернатив
eco_alternatives = {
    "пакет": "шопер из хлопка - служит годамию , не вредят природе",
    "бутылка": "многоразовая бутылка из нержавейки или стекла",
    "трубочка": "металическая , бамбуковая трубочка",
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я эко-альтернатива бот , напиши мне вещь (/alternative предмет) , и я предложу экологичную замену")

@bot.message_handler(commands=['alternative'])
def send_alternative(message):
    words = message.text.split()
    if len(words) == 2:
        m = words[1]
        if m in eco_alternatives:
            return bot.send_message(message.chat.id, eco_alternatives[m] )
    return bot.send_message(message.chat.id, "вы не написали материал или такого материала нету в базе данных:(" )

                



    




@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()