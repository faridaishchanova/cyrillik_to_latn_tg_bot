import telebot
from transliterate import to_cyrillic, to_latin 
TOKEN = '8767880292:AAEv7lKA7-bEz9O3HFjaV_dxWFsq7Cw1Pt4'
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
	bot.reply_to(message, "Assalomu aleykum!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
	text = message.text	
	if text.isascii():
		bot.reply_to(message, to_cyrillic(text))
	else:
		bot.reply_to(message, to_latin(text))

bot.infinity_polling()