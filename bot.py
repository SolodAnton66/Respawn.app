import os
import random
import telebot
from telebot import types
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()

# Отримуємо токен бота безпечно (не зберігаємо токен у коді)
TOKEN = os.getenv("BOT_TOKEN")

# Створюємо екземпляр бота
bot = telebot.TeleBot(TOKEN)

# Вбудований список із 5 підказок для швидкого вибору на вечір (/pick)
EVENING_IDEAS = [
    "🎬 Кіносеанс: Перегляд фіналу кіберспортивного турніру (Major з CS2 або The International) під піцу.",
    "🎮 Кооперативна катка: Проходження сюжетної гри на двох або вчотирьох (It Takes Two, Lethal Company або Helldivers 2).",
    "🍿 Документалка + розігрів: Перегляд фільму «Free to Play» або «True Sight», а потім 2–3 рейтингові матчі.",
    "🏆 Міні-турнір серед своїх: Швидкі матчі 1 на 1 або 2 на 2 на виліт у улюбленому шутері чи файтингу.",
    "📽️ Фантастичний кіновечір: Перегляд фільму про віртуальну реальність («Першому гравцю приготуватися» або «Трон: Спадок»)."
]

# База фільмів за жанрами для вкладки «Фільми»
FILMS = {
    "horror": (
        "👻 <b>Жахи та трилери:</b>\n\n"
        "• <b>П'ять ночей у Фредді (2023)</b> — IMDb 5.4. Хорор за культовою грою про охоронця піцерії.\n"
        "• <b>Сайлент Хілл (2006)</b> — IMDb 6.5. Атмосферна екранізація містичної відеогри.\n"
        "• <b>Залишитись живим (2006)</b> — IMDb 5.0. Смертельна гра, події якої переносяться в реальність.\n"
        "• <b>Клаустрофоби (2019)</b> — IMDb 6.4. Небезпечний квест на виживання для компанії."
    ),
    "esports": (
        "🏆 <b>Кіберспорт та доку:</b>\n\n"
        "• <b>Free to Play (2014)</b> — IMDb 7.9. Документалка про турнір The International з Dota 2.\n"
        "• <b>True Sight (2019)</b> — IMDb 9.1. Закулісся фіналу чемпіонату світу з Dota 2.\n"
        "• <b>Ґран Туризмо (2023)</b> — IMDb 7.1. Реальна історія геймера, який став автогонщиком.\n"
        "• <b>Аватар короля (2019)</b> — IMDb 7.5. Історія повернення легенди кіберспорту."
    ),
    "scifi": (
        "🚀 <b>Фантастика та VR:</b>\n\n"
        "• <b>Першому гравцю приготуватися (2018)</b> — IMDb 7.4. Пригоди у віртуальному світі OASIS.\n"
        "• <b>Персонаж (2021)</b> — IMDb 7.1. Комедійний екшн про NPC у відеогрі.\n"
        "• <b>Трон: Спадок (2010)</b> — IMDb 6.8. Неоновий кіберсвіт і віртуальні бої.\n"
        "• <b>На межі майбутнього (2014)</b> — IMDb 7.9. Фантастика з ефектом рестарту дня."
    ),
    "comedy": (
        "😂 <b>Комедії та пригоди:</b>\n\n"
        "• <b>Джуманджі: Поклик джунглів (2017)</b> — IMDb 6.9. Друзі потрапляють усередину відеогри.\n"
        "• <b>Підземелля і дракони (2023)</b> — IMDb 7.2. Веселе фентезі за настільною RPG.\n"
        "• <b>Скотт Пілігрим проти всіх (2010)</b> — IMDb 7.5. Комедія за правилами аркадних файтингів.\n"
        "• <b>Пікселі (2015)</b> — IMDb 5.6. Битва з персонажами класичних ігор 80-х."
    )
}

# База відеоігор за категоріями для вкладки «Відеоігри»
GAMES = {
    "coop": (
        "🤝 <b>Кооператив (2–4 гравці):</b>\n\n"
        "• <b>It Takes Two</b> — пригода на двох з унікальними механіками.\n"
        "• <b>Helldivers 2</b> — динамічний кооперативний шутер на 4 гравців.\n"
        "• <b>Lethal Company</b> — кооп-хорор про збір металобрухту на монстро-місяцях.\n"
        "• <b>Baldur's Gate 3</b> — масштабна RPG для проходження компанією."
    ),
    "esports": (
        "🎯 <b>Кіберспорт та шутери:</b>\n\n"
        "• <b>Counter-Strike 2</b> — класичний тактичний шутер 5 на 5.\n"
        "• <b>Dota 2</b> — командна MOBA-стратегія.\n"
        "• <b>Valorant</b> — динамічний шутер зі здібностями агентів.\n"
        "• <b>Rocket League</b> — футбол на реактивних авто (матчі по 5 хвилин)."
    ),
    "party": (
        "🎉 <b>Вечірні фанові ігри:</b>\n\n"
        "• <b>Among Us</b> — пошук зрадника на космічному кораблі.\n"
        "• <b>Party Animals</b> — веселі фізичні бійки звірят на аренах.\n"
        "• <b>Gartic Phone</b> — зіпсований телефон із малюванням у браузері.\n"
        "• <b>Jackbox Party Pack</b> — набір вікторин із керуванням зі смартфонів."
    )
}


# Створення головного меню з інлайн-кнопками
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🎬 Фільми", callback_data="films"),
        types.InlineKeyboardButton("🎮 Відеоігри", callback_data="games")
    )
    markup.add(
        types.InlineKeyboardButton("🎲 Ідея на вечір", callback_data="pick_idea"),
        types.InlineKeyboardButton("ℹ️ Довідка", callback_data="help")
    )
    markup.add(
        types.InlineKeyboardButton("🤖 Про бота", callback_data="about")
    )
    return markup


# Обробник команд /start та /menu
@bot.message_handler(commands=["start", "menu"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "👋 Вітаю у боті <b>«Плейлист та Катки»</b>! 🎮🎬\n\n"
        "Я — ваш довідник-підказка для вечірніх ігрових та кіносесій. "
        "Допоможу компанії друзів швидко обрати формат вечора без довгих домовленостей.\n\n"
        "🏠 <b>Головне меню</b> — оберіть потрібний розділ:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# Обробник команди /help
@bot.message_handler(commands=["help"])
def send_help(message):
    bot.send_message(
        message.chat.id,
        "📋 <b>Доступні команди бота «Плейлист та Катки»:</b>\n\n"
        "/start — привітання та головне меню\n"
        "/pick — отримати випадкову підказку на вечір\n"
        "/help — показати цей список команд і довідку",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# Обробник команди /pick
@bot.message_handler(commands=["pick"])
def pick_activity(message):
    chosen_idea = random.choice(EVENING_IDEAS)
    bot.send_message(
        message.chat.id,
        f"🎲 <b>Твій формат на цей вечір:</b>\n\n{chosen_idea}",
        parse_mode="HTML"
    )


# Обробник натискань на інлайн-кнопки
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    # Повернення в головне меню
    if call.data == "home":
        bot.edit_message_text(
            "🏠 <b>Головне меню «Плейлист та Катки»</b>\n\nОберіть потрібний розділ:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=main_menu(),
            parse_mode="HTML"
        )

    # Меню вибору жанрів фільмів
    elif call.data == "films":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("👻 Жахи", callback_data="genre_horror"),
            types.InlineKeyboardButton("🏆 Кіберспорт", callback_data="genre_esports")
        )
        markup.add(
            types.InlineKeyboardButton("🚀 Фантастика", callback_data="genre_scifi"),
            types.InlineKeyboardButton("😂 Комедії", callback_data="genre_comedy")
        )
        markup.add(
            types.InlineKeyboardButton("⬅️ Назад до меню", callback_data="home")
        )
        bot.edit_message_text(
            "🎬 <b>Кіберспортивний кінотеатр</b>\n\nОберіть жанр фільмів:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Показ списку фільмів обраного жанру
    elif call.data.startswith("genre_"):
        genre = call.data.replace("genre_", "")
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("⬅️ До вибору жанру", callback_data="films"),
            types.InlineKeyboardButton("🏠 Головне меню", callback_data="home")
        )
        bot.edit_message_text(
            FILMS.get(genre, "Список порожній."),
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Меню вибору категорій відеоігор
    elif call.data == "games":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("🤝 Кооператив (2–4 гравці)", callback_data="gcat_coop"),
            types.InlineKeyboardButton("🎯 Кіберспорт та шутери", callback_data="gcat_esports"),
            types.InlineKeyboardButton("🎉 Вечірні фанові ігри", callback_data="gcat_party"),
            types.InlineKeyboardButton("⬅️ Назад до меню", callback_data="home")
        )
        bot.edit_message_text(
            "🎮 <b>Довідник відеоігор для компанії</b>\n\nОберіть категорію:",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Показ списку відеоігор обраної категорії
    elif call.data.startswith("gcat_"):
        cat = call.data.replace("gcat_", "")
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("⬅️ До категорій ігор", callback_data="games"),
            types.InlineKeyboardButton("🏠 Головне меню", callback_data="home")
        )
        bot.edit_message_text(
            GAMES.get(cat, "Список порожній."),
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Випадкова підказка на вечір з кнопки меню
    elif call.data == "pick_idea":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("🔄 Інший варіант", callback_data="pick_idea"),
            types.InlineKeyboardButton("⬅️ Назад до меню", callback_data="home")
        )
        bot.edit_message_text(
            f"🎲 <b>Твій формат на цей вечір:</b>\n\n{random.choice(EVENING_IDEAS)}",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Довідка
    elif call.data == "help":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до меню", callback_data="home"))
        bot.edit_message_text(
            "ℹ️ <b>Довідка</b>\n\n"
            "Команди: /start, /help, /pick.\n"
            "Обирайте фільми за жанрами, ігри для компанії або тисніть «Ідея на вечір»!",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    # Про бота
    elif call.data == "about":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до меню", callback_data="home"))
        bot.edit_message_text(
            "🤖 <b>Про бота «Плейлист та Катки»</b>\n\n"
            "Довідник-підказка для друзів, які разом грають у відеоігри та влаштовують кіновечори — "
            "щоб швидко обирати формат вечора без довгих домовленостей.",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=markup,
            parse_mode="HTML"
        )

    bot.answer_callback_query(call.id)


# Запуск нескінченного циклу роботи бота
if __name__ == "__main__":
    bot.remove_webhook()
    print("Бот «Плейлист та Катки» успішно запущений!")
    bot.infinity_polling()
