import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from config import TOKEN
from database import Database

bot = telebot.TeleBot(TOKEN)
db = Database()


def keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(
        KeyboardButton("+1"),
        KeyboardButton("🔄 Сбросить")
    )
    return kb

@bot.message_handler(commands=["start"])
def start(message):
    count = db.get_count(message.from_user.id)
    bot.send_message(
        message.chat.id,
        f"Привет! Я бот-счётчик 👇\n\n"
        f"Текущее значение: {count}",
        reply_markup=keyboard()
    )


@bot.message_handler(content_types=["text"])
def handle(message):
    user_id = message.from_user.id

    if message.text == "+1":
        value = db.increment(user_id)
        bot.send_message(user_id, f"Значение: {value}", reply_markup=keyboard())

    elif message.text == "🔄 Сбросить":
        db.reset(user_id)
        bot.send_message(user_id, "Значение сброшено: 0", reply_markup=keyboard())

    else:
        value = db.get_count(user_id)
        bot.send_message(user_id, f"Используй кнопки.\nЗначение: {value}", reply_markup=keyboard())


bot.infinity_polling()










