import telebot
from config import TOKEN
from logic import gen_pass
import random,time,threading
import os

# Замени 'TOKEN' на токен твоего бота
bot = telebot.TeleBot(TOKEN)
it_memes = os.listdir("./sliva/it")

def send_remind2(id, pause, text):
    time.sleep(pause)
    bot.send_message(id, text)


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['password'])
def send_bye(message):
    password = gen_pass(10)
    bot.reply_to(message, f"ваш сгенерированый пароль: {password}")

    words = message.text.split()
    if len(words) > 1:
        password = gen_pass (int (words [1]) )
        bot.reply_to(message, f"Ваш сгенерированый пароль: {password}")
    else:
        bot. reply_to(message, "Вы не указали длину пароля (например /password 15)")

@bot.message_handler(commands=['heh'])
def send_heh(message):
        count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
        bot.reply_to(message, "he" * count_heh)

@bot.message_handler(commands=['remind' ])
def send_remind(message):
    words = message.text.split()
    if len(words) > 2:
        pause = int(words[1]) * 60
        if len(words) == 3:
            text = words[2]
        else:
            text =  ""
            for i in list(words[2:]):
               text += i + " "
        t = threading.Thread(target= send_remind2, args =(message.chat.id,text))
        t.start()
        bot.reply_to(message, "Напоминание установлено")
    else:
        bot.reply_to(message, "Неверный ввод команды (/remind 5 моё первое напоминание)")

@bot.message_handler(commands=['meme' ])
def send_meme(message) :
    words = message.text.split()
    if len(words) == 2:
        mem_number = int(words[1])
        if 1 <= mem_number <= len(it_memes):
            with open(f"./sliva/it/{it_memes[mem_number - 1]}", "rb") as f: 
                return bot.send_photo(message.chat.id, f )
    with open(f"./sliva/it/{random.choice(it_memes)}", "rb") as f: 
        return bot.send_photo(message.chat.id, f)



@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()