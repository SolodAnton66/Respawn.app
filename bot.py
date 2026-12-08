import os
import random
import telebot
from telebot import types

# Спробуємо взяти токен з оточення (як вимагає завдання).
# Якщо ти тестуєш локально і не хочеш створювати файл .env — просто встав свій токен замість "ВСТАВ_СВІЙ_ТОКЕН_СЮДИ"
TOKEN = os.getenv("BOT_TOKEN") or "9159012087:AAEhseJjUU77S0pUzqqCnOUnPJXa-BWv2TQ"

# Створюємо бота
bot = telebot.TeleBot(TOKEN)

# 5 підказок для команди /pick
EVENING_IDEAS = [
    "🎬 Кіносеанс: Перегляд фіналу кіберспортивного турніру (CS2 або Dota 2) під піцу.",
    "🎮 Кооперативна катка: Проходження сюжетної гри на двох або вчотирьох (It Takes Two або Helldivers 2).",
    "🍿 Документалка + розігрів: Фільм «Free to Play», а потім 2–3 рейтингові матчі.",
    "🏆 Міні-турнір серед своїх: Швидкі матчі 1 на 1 або 2 на 2 на виліт.",
    "📽️ Фантастичний кіновечір: Перегляд фільму «Першому гравцю приготуватися»."
]

# База фільмів за жанрами
FILMS = {
    "horror": "👻 <b>Жахи:</b>\n• П'ять ночей у Фредді (2023)\n• Сайлент Хілл (2006)\n• Залишитись живим (2006)\n• Клаустрофоби (2019)",
    "esports": "🏆 <b>Кіберспорт:</b>\n• Free to Play (2014)\n• True Sight (2019)\n• Ґран Туризмо (2023)\n• Аватар короля (2019)",
    "scifi": "🚀 <b>Фантастика:</b>\n• Першому гравцю приготуватися (2018)\n• Персонаж / Free Guy (2021)\n• Трон: Спадок (2010)\n• Матриця (1999)",
    "comedy": "😂 <b>Комедії:</b>\n• Джуманджі: Поклик джунглів (2017)\n• Підземелля і дракони (2023)\n• Скотт Пілігрим проти всіх (2010)\n• Пікселі (2015)"
}

# База ігор
GAMES = {
    "coop": "🤝 <b>Кооператив:</b>\n• It Takes Two\n• Helldivers 2\n• Lethal Company\n• Baldur's Gate 3",
    "esports": "🎯 <b>Кіберспорт:</b>\n• Counter-Strike 2\n• Dota 2\n• Valorant\n• Rocket League",
    "party": "🎉 <b>Для компанії:</b>\n• Among Us\n• Party Animals\n• Gartic Phone\n• Jackbox Party Pack"
}

# Головне меню
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🎬 Фільми", callback_data="films"),
        types.InlineKeyboardButton("🎮 Відеоігри", callback_data="games")
    )
    markup.add(
        types.InlineKeyboardButton("🎲 Ідея на вечір", callback_data="pick_idea"),
        types.InlineKeyboardButton("ℹ️ Допомога", callback_data="help")
    )
    return markup

# Команда /start
@bot.message_handler(commands=["start", "menu"])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Вітаю у боті <b>«Плейлист та Катки»</b>! 🎮🎬\n\n"
        "Обирай формат вечора за допомогою кнопок нижче або тисни /pick:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

# Команда /help
@bot.message_handler(commands=["help"])
def help_cmd(message):
    bot.send_message(
        message.chat.id,
        "📋 <b>Команди бота:</b>\n"
        "/start — головне меню\n"
        "/pick — випадкова ідея на вечір\n"
        "/help — довідка",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

# Команда /pick
@bot.message_handler(commands=["pick"])
def pick_cmd(message):
    idea = random.choice(EVENING_IDEAS)
    bot.send_message(message.chat.id, f"🎲 <b>Твій вечір:</b>\n\n{idea}", parse_mode="HTML")

# Обробка всіх кнопок
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "home":
        bot.edit_message_text("🏠 <b>Головне меню:</b>", call.message.chat.id, call.message.message_id, reply_markup=main_menu(), parse_mode="HTML")

    elif call.data == "films":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("👻 Жахи", callback_data="f_horror"),
            types.InlineKeyboardButton("🏆 Кіберспорт", callback_data="f_esports"),
            types.InlineKeyboardButton("🚀 Фантастика", callback_data="f_scifi"),
            types.InlineKeyboardButton("😂 Комедії", callback_data="f_comedy"),
            types.InlineKeyboardButton("⬅️ Назад", callback_data="home")
        )
        bot.edit_message_text("🎬 <b>Обери жанр фільмів:</b>", call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    elif call.data.startswith("f_"):
        genre = call.data.replace("f_", "")
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ До жанрів", callback_data="films"))
        bot.edit_message_text(FILMS[genre], call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    elif call.data == "games":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("🤝 Кооператив", callback_data="g_coop"),
            types.InlineKeyboardButton("🎯 Кіберспорт", callback_data="g_esports"),
            types.InlineKeyboardButton("🎉 Для компанії", callback_data="g_party"),
            types.InlineKeyboardButton("⬅️ Назад", callback_data="home")
        )
        bot.edit_message_text("🎮 <b>Обери категорію ігор:</b>", call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    elif call.data.startswith("g_"):
        cat = call.data.replace("g_", "")
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ До ігор", callback_data="games"))
        bot.edit_message_text(GAMES[cat], call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    elif call.data == "pick_idea":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🔄 Ще варіант", callback_data="pick_idea"))
        markup.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="home"))
        bot.edit_message_text(f"🎲 <b>Твій вечір:</b>\n\n{random.choice(EVENING_IDEAS)}", call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    elif call.data == "help":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад", callback_data="home"))
        bot.edit_message_text("ℹ️ Натискай кнопки в меню або пиши /pick, щоб обрати гру чи фільм на вечір!", call.message.chat.id, call.message.message_id, reply_markup=markup, parse_mode="HTML")

    bot.answer_callback_query(call.id)

# Запуск бота
if __name__ == "__main__":
    bot.remove_webhook()
    print("✅ Бот запущений! Заходь у Telegram і пиши /start")
    bot.infinity_polling()
