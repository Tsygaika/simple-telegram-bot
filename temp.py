import telebot

# Замени на свой токен!
TOKEN = "5989893213:AAFtBt46olJPvrMOUYFPgXxcyYNPOeK0_eI"

# Создаем бота
bot = telebot.TeleBot(TOKEN)

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"Привет, {name}! Я эхо-бот. Просто напиши мне что-нибудь.")

# Обработчик всех текстовых сообщений
@bot.message_handler(content_types=['text'])
def echo(message):
    user_text = message.text
    # Отправляем обратно то же самое
    bot.send_message(message.chat.id, f"Вы написали: {user_text}")

# Запускаем бота
print("Бот запущен! Ожидаю сообщений...")
bot.infinity_polling()