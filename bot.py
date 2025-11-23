import telebot

# Пока используй токен напрямую для тестов
bot = telebot.TeleBot("8526839095:AAFDVilDJ1cJfPFYIFWrFlVu8bTDzRhXUWw")

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn = telebot.types.InlineKeyboardButton(
        "📱 Открыть ленту", 
        web_app=telebot.types.WebAppInfo(url="https://google.com")
    )
    markup.add(btn)
    
    bot.send_message(
        message.chat.id,
        "Привет! Я бот для репостов 🚀\nСкоро здесь будет твоя лента!",
        reply_markup=markup
    )

@bot.message_handler(content_types=['text'])
def handle_text(message):
    bot.reply_to(message, "✅ Круто! Лента скоро будет готова!")

print("Бот запущен!")
bot.polling()