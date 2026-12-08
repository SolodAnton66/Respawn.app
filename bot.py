import os
import random
import requests
import telebot
from telebot import types
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()

# Отримуємо токен бота через змінну оточення (у коді не зберігаємо)
raw_token = os.getenv("BOT_TOKEN")
TOKEN = raw_token.strip().strip('"').strip("'") if raw_token else ""

if not TOKEN:
    raise RuntimeError(
        "Не знайдено BOT_TOKEN! Перевір файл .env (має бути рядок BOT_TOKEN=твій_токен)"
    )

# Ініціалізуємо бота
bot = telebot.TeleBot(TOKEN)

CITIES = {
    "kyiv": ("Київ", 50.4501, 30.5234),
    "lviv": ("Львів", 49.8397, 24.0297),
    "odesa": ("Одеса", 46.4825, 30.7233),
    "kharkiv": ("Харків", 49.9935, 36.2304),
    "dnipro": ("Дніпро", 48.4647, 35.0462),
}

# База фільмів за жанрами для вкладки «Фільми»
FILMS = {
    "horror": (
        "👻 <b>Жахи та трилери:</b>\n\n"
        "• <b>П'ять ночей у Фредді (2023)</b> — IMDb 5.4. Хорор за відомою грою про охоронця піцерії.\n"
        "• <b>Сайлент Хілл (2006)</b> — IMDb 6.5. Атмосферна екранізація культової гри жахів.\n"
        "• <b>Залишитись живим (2006)</b> — IMDb 5.0. Смертельна відеогра, події якої переносяться в реальність.\n"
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
        "• <b>Першому гравцю приготуватися (2018)</b> — IMDb 7.4. Пригоди у величезному VR-світі OASIS.\n"
        "• <b>Персонаж (2021)</b> — IMDb 7.1. Комедійний екшн про NPC у відеогрі.\n"
        "• <b>Трон: Спадок (2010)</b> — IMDb 6.8. Неоновий кіберсвіт і віртуальні бої.\n"
        "• <b>На межі майбутнього (2014)</b> — IMDb 7.9. Фантастика з ефектом «збереження» дня."
    ),
    "comedy": (
        "😂 <b>Комедії та пригоди:</b>\n\n"
        "• <b>Джуманджі: Поклик джунглів (2017)</b> — IMDb 6.9. Друзі потрапляють усередину відеогри.\n"
        "• <b>Підземелля і дракони (2023)</b> — IMDb 7.2. Веселе фентезі за настільною RPG.\n"
        "• <b>Скотт Пілігрим проти всіх (2010)</b> — IMDb 7.5. Комедія за правилами аркадних файтингів.\n"
        "• <b>Пікселі (2015)</b> — IMDb 5.6. Битва з персонажами класичних ігор 80-х."
    ),
}

# Вбудований список із 5 підказок для швидкого вибору на вечір (/pick)
EVENING_IDEAS = [
    "🎬 Кіносеанс: Перегляд фіналу кіберспортивного турніру (Major з CS2 або The International) під піцу.",
    "🎮 Кооперативна катка: Проходження сюжетної гри на двох або вчотирьох (It Takes Two, Lethal Company або Helldivers 2).",
    "🍿 Документалка + розігрів: Перегляд фільму «Free to Play» або «True Sight», а потім 2–3 рейтингові матчі.",
    "🏆 Міні-турнір серед своїх: Швидкі матчі 1 на 1 або 2 на 2 на виліт у улюбленому шутері чи файтингу.",
    "📽️ Фантастичний кіновечір: Перегляд фільму про віртуальну реальність («Першому гравцю приготуватися» або «Трон: Спадок»).",
]


# ЖИВІ ДАНІ З ВІДКРИТИХ API
def get_weather_text(city_key: str = "kyiv") -> str:
    city_name, lat, lon = CITIES.get(city_key, CITIES["kyiv"])
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        current = resp.json().get("current_weather", {})
        temp = current.get("temperature")
        wind = current.get("windspeed")
        if temp is None:
            return f"⚠️ Не вдалося отримати погоду для <b>{city_name}</b>."
        return (
            f"🌤 <b>Погода — {city_name}</b>\n\n"
            f"🌡 Температура: <b>{temp}°C</b>\n"
            f"💨 Вітер: <b>{wind} км/год</b>"
        )
    except requests.RequestException:
        return "⚠️ Сервіс погоди тимчасово недоступний. Спробуй пізніше."


def get_nbu_rates_text() -> str:
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        wanted = {"USD", "EUR", "PLN"}
        found = {}
        for item in data:
            code = item.get("cc")
            if code in wanted and item.get("rate") is not None:
                found[code] = item.get("rate")

        if not found:
            return "⚠️ Не вдалося отримати курси валют НБУ."

        lines = ["💱 <b>Актуальні курси валют (НБУ):</b>\n"]
        for code in ("USD", "EUR", "PLN"):
            if code in found:
                lines.append(f"• <b>{code}</b>: {found[code]:.2f} грн")
        return "\n".join(lines)
    except requests.RequestException:
        return "⚠️ Сервіс курсів валют тимчасово недоступний. Спробуй пізніше."


# ГОЛОВНЕ МЕНЮ
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)

    markup.add(
        types.InlineKeyboardButton("🎬 Фільми", callback_data="films"),
        types.InlineKeyboardButton("🎲 Ідея на вечір", callback_data="pick_idea"),
    )

    markup.add(
        types.InlineKeyboardButton("🌤 Погода", callback_data="weather_kyiv"),
        types.InlineKeyboardButton("💱 Курси валют", callback_data="rates"),
    )

    markup.add(
        types.InlineKeyboardButton("👤 Профіль", callback_data="profile"),
        types.InlineKeyboardButton("⚙️ Налаштування", callback_data="settings"),
    )

    markup.add(
        types.InlineKeyboardButton("💰 Баланс", callback_data="balance"),
        types.InlineKeyboardButton("🔔 Сповіщення", callback_data="notifications"),
    )

    markup.add(
        types.InlineKeyboardButton("ℹ️ Допомога", callback_data="help"),
        types.InlineKeyboardButton("🤖 Про бота", callback_data="about"),
    )

    return markup


# КОМАНДИ /START ТА /MENU
@bot.message_handler(commands=["start", "menu"])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Вітаю у боті <b>«Плейлист та Катки»</b>!\n\n"
        "Я — ваш довідник-підказка для вечірніх ігрових та кіносесій.\n\n"
        "🏠 <b>Головне меню</b>\n\n"
        "Оберіть потрібний розділ:",
        reply_markup=main_menu(),
        parse_mode="HTML",
    )


# КОМАНДА /HELP
@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "ℹ️ <b>Довідка по командах бота «Плейлист та Катки»:</b>\n\n"
        "/start або /menu — відкрити головне меню\n"
        "/pick — отримати випадкову підказку на вечір\n"
        "/weather [місто] — погода онлайн (kyiv, lviv, odesa, kharkiv, dnipro)\n"
        "/rates — актуальні курси валют НБУ (USD, EUR, PLN)\n"
        "/help — показати цей список команд і довідку",
        reply_markup=main_menu(),
        parse_mode="HTML",
    )


# КОМАНДА /PICK
@bot.message_handler(commands=["pick"])
def pick_command(message):
    idea = random.choice(EVENING_IDEAS)
    bot.send_message(
        message.chat.id,
        f"🎲 <b>Підказка на вечір:</b>\n\n{idea}",
        parse_mode="HTML",
    )


# КОМАНДА /WEATHER
@bot.message_handler(commands=["weather"])
def weather_command(message):
    parts = message.text.split(maxsplit=1)
    city_key = parts[1].strip().lower() if len(parts) > 1 else "kyiv"
    if city_key not in CITIES:
        bot.reply_to(
            message,
            "Невідоме місто. Доступні: <code>kyiv</code>, <code>lviv</code>, "
            "<code>odesa</code>, <code>kharkiv</code>, <code>dnipro</code>.",
            parse_mode="HTML",
        )
        return
    bot.send_chat_action(message.chat.id, "typing")
    bot.reply_to(message
