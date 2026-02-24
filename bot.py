import telebot
from telebot import types

TOKEN = "8524682058:AAHeXWxt59I7AcVxiJkWCHis3a4Yo2NtBX4"  # <-- вставь сюда токен своего бота
ADMIN_ID = 1509867413  # <-- сюда будут приходить заказы

bot = telebot.TeleBot(TOKEN)

# ----------------- товары -----------------
products = [{
        "name": "Рулет фермерский в/к",
        "price": 990,
        "photo": "AgACAgIAAxkBAAPjaZl4ATDqViFlOpjk8zzvXa-TQiUAAvkVaxuJkdBIPVcgO0znh0kBAAMCAAN5AAM6BA"
    },
    {
        "name": "Грудинка в/к",
        "price": 890,
        "photo": "AgACAgIAAxkBAAMNaZlQw88kfvP2waA1LIWToQffojIAAjwUaxuJkdBIin3PbIOHe9MBAAMCAAN5AAM6BA"
    },
    {
        "name": "Колбаса Киевская в/к",
        "price": 1030,
        "photo": "AgACAgIAAxkBAAMPaZlQ5XtFaK0AATkUM9KefV9H_GurAAI_FGsbiZHQSGAd8CtZY3Y0AQADAgADeQADOgQ"
    },
    {
        "name": "Колбаса Вареная",
        "price": 930,
        "photo": "AgACAgIAAxkBAAMRaZlQ_u4zuiLKVaDCWirWqQy7v6kAAkAUaxuJkdBIpk3sPY81-ZMBAAMCAAN5AAM6BA"
    },
    {
        "name": "Ветчина рубленая",
        "price": 1150,
        "photo": "AgACAgIAAxkBAAMTaZlRPJ8_sNBHsN8K5dnunOCPYBEAAkUUaxuJkdBIubznUq7F9sIBAAMCAAN5AAM6BA"
    },
    {
        "name": "Сало домашнее маринованное",
        "price": 910,
        "photo": "AgACAgIAAxkBAAMVaZlRVBVvvzz5dUKZ_HM4ELRd4HYAAkcUaxuJkdBIsFzGYS3Yz_MBAAMCAAN5AAM6BA"
    },
    {
        "name": "Сало домашнее сырокопченое",
        "price": 940,
        "photo": "AgACAgIAAxkBAAMXaZlReCLinsJIDmEuudwOR8OvbKMAAkkUaxuJkdBIxLBs2MTt2VkBAAMCAAN5AAM6BA"
    },
    {
        "name": "Карбонад сырокопченый",
        "price": 1050,
        "photo": "AgACAgIAAxkBAAMZaZlRjaTqkXXrWxPPhS1qVnKGGXYAAkoUaxuJkdBI5JBkzuuOuXQBAAMCAAN5AAM6BA"
    },
    {
        "name": "Печень кролика замороженыя",
        "price": 750,
        "photo": "AgACAgIAAxkBAAM5aZlgLK_kRxteHZXoCPp4hgSFc9sAAgMVaxuJkdBIgVMmuhHXVVQBAAMCAANtAAM6BA"
    },
    {
        "name": "Мясные хрящики в/к",
        "price": 630,
        "photo": "AgACAgIAAxkBAAM9aZljcVfbi23wYqa5AAHIsHWmdApZAAIlFWsbiZHQSNIPWYSNbB-AAQADAgADbQADOgQ"
    },
    {
        "name": "Тушенка из курицы",
        "price": 380,
        "photo": "AgACAgIAAxkBAAMbaZlSrgVrKhCu-ahXomFUUZCVjoMAAlQUaxuJkdBIplJeyqXXO4gBAAMCAAN5AAM6BA"
    },
    {
        "name": "Тушенка из свинины",
        "price": 410,
        "photo": "AgACAgIAAxkBAAMdaZlSzQv3ZJC5XP99UD4J-3JugzcAAlYUaxuJkdBInfNsPDEY3IEBAAMCAAN5AAM6BA"
    },
    {
        "name": "Тушенка из кролика",
        "price": 600,
        "photo": "AgACAgIAAxkBAAMfaZlS71wYse2AkWEmoEmsEtWweoAAAlcUaxuJkdBITNJs1azGECMBAAMCAAN5AAM6BA"
    },
    {
        "name": "Тушенка из индейка",
        "price": 650,
        "photo": "AgACAgIAAxkBAAMhaZlTuEIL3ho5AAF3NraNldpR6Nt_AAJ6FGsbiZHQSFnkPD8Rmg_QAQADAgADeQADOgQ"
    },
    {
        "name": "Кролик в/к",
        "price": 1210,
        "photo": "AgACAgIAAxkBAAMjaZlT8xX6Rqj9IbihLCc44eheuNcAAnwUaxuJkdBI52026abvSdUBAAMCAAN5AAM6BA"
    },
    {
        "name": "Кролик охлажденный",
        "price": 650,
        "photo": "AgACAgIAAxkBAAM7aZlipDlSyWOHdrbEPCONHBoHBCAAAhMVaxuJkdBIGKj7xJ4jNHcBAAMCAANtAAM6BA"
    },
    {
        "name": "Полутушка куриная в/к",
        "price": 720,
        "photo": "AgACAgIAAxkBAAMlaZlUc2a1Ausqs0J2UzIF-k9fPgkAAoEUaxuJkdBIg2g5r4aIsjgBAAMCAAN5AAM6BA"
    },
    {
        "name": "Колбаски для жарки",
        "price": 910,
        "photo": "AgACAgIAAxkBAAMnaZlVNPXxsG7Mc800iCziQWHeuxcAAoQUaxuJkdBIUfJBPHFpJqcBAAMCAAN5AAM6BA"
    },
    {
        "name": "Масленный паштет из лосося",
        "price": 450,
        "photo": "AgACAgIAAxkBAAMpaZlWVryWxAfvlAWQvzwdzoQlpOwAAowUaxuJkdBItIKLcNVYddsBAAMCAAN5AAM6BA"
    },
    {
        "name": "Горбыша х/к",
        "price": 1160,
        "photo": "AgACAgIAAxkBAAMraZlWqpP0tYca5PDSufqXQJRZc5wAAo8UaxuJkdBIh8Y968N6va8BAAMCAAN5AAM6BA"
    },
    {
        "name": "Скумбрия х/к",
        "price": 970,
        "photo": "AgACAgIAAxkBAAMtaZlWw-yp4TLp18aYEGbcXCKeQzMAApAUaxuJkdBIbwxfkIoPWJoBAAMCAAN5AAM6BA"
    },
    {
        "name": "Форель х/к",
        "price": 2250,
        "photo": "AgACAgIAAxkBAAMvaZlW5OYGv0t6H6OS-4O2zoali2gAApIUaxuJkdBIz1Ka5cYfUsIBAAMCAAN5AAM6BA"
    }, 
]

# ----------------- корзины -----------------
user_carts = {}  # {user_id: {product_index: quantity}}

# ----------------- старт -----------------
@bot.message_handler(commands=["start"])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(
        types.KeyboardButton("Посмотреть товары"),
        types.KeyboardButton("Задать вопрос")
    )
    bot.send_message(message.chat.id, "Добро пожаловать! Выберите действие:", reply_markup=markup)

# ----------------- показать товары -----------------
@bot.message_handler(func=lambda m: m.text == "Посмотреть товары")
def show_products(message):
    for index, product in enumerate(products):
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🛒 Заказать", callback_data=f"order_{index}"))
        bot.send_photo(message.chat.id, product["photo"],
                       caption=f"{product['name']}\nЦена: {product['price']} руб.",
                       reply_markup=markup)

# ----------------- задать вопрос -----------------
@bot.message_handler(func=lambda m: m.text == "Задать вопрос")
def ask_question(message):
    # ссылка открывает чат с администратором по ID
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Написать администратору", url=f"tg://user?id={ADMIN_ID}"))
    bot.send_message(message.chat.id, "Нажмите на кнопку, чтобы написать администратору:", reply_markup=markup)

# ----------------- генерация текста корзины -----------------
def generate_cart_text(user_id):
    cart = user_carts.get(user_id, {})
    if not cart:
        return "Ваша корзина пуста."
    text = "🛒 Ваша корзина:\n"
    total = 0
    for idx, qty in cart.items():
        product = products[idx]
        subtotal = product['price'] * qty
        text += f"{product['name']} x{qty} — {subtotal} руб.\n"
        total += subtotal
    text += f"Итого: {total} руб."
    return text

# ----------------- генерация кнопок корзины -----------------
def generate_cart_markup(user_id):
    cart = user_carts.get(user_id, {})
    markup = types.InlineKeyboardMarkup()
    for idx, qty in cart.items():
        product = products[idx]
        buttons = [
            types.InlineKeyboardButton("➖", callback_data=f"decrease_{idx}"),
            types.InlineKeyboardButton(f"{product['name']} x{qty}", callback_data="none"),
            types.InlineKeyboardButton("➕", callback_data=f"increase_{idx}"),
            types.InlineKeyboardButton("❌", callback_data=f"remove_{idx}")
        ]
        markup.row(*buttons)
    if cart:
        markup.add(types.InlineKeyboardButton("🛒 Оформить заказ", callback_data="checkout"))
    return markup

# ----------------- добавить товар в корзину -----------------
@bot.callback_query_handler(func=lambda call: call.data.startswith("order_"))
def add_to_cart(call):
    user_id = call.from_user.id
    idx = int(call.data.split("_")[1])
    if user_id not in user_carts:
        user_carts[user_id] = {}
    user_carts[user_id][idx] = user_carts[user_id].get(idx, 0) + 1

    text = generate_cart_text(user_id)
    markup = generate_cart_markup(user_id)
    try:
        bot.answer_callback_query(call.id, text=f"{products[idx]['name']} добавлен в корзину!")
    except:
        pass
    bot.send_message(user_id, text, reply_markup=markup)

# ----------------- редактирование корзины -----------------
@bot.callback_query_handler(func=lambda c: any(c.data.startswith(p) for p in ["increase_", "decrease_", "remove_"]))
def edit_cart(call):
    user_id = call.from_user.id
    data = call.data
    idx = int(data.split("_")[1])
    cart = user_carts.get(user_id, {})

    if data.startswith("increase_"):
        cart[idx] = cart.get(idx, 0) + 1
    elif data.startswith("decrease_"):
        if idx in cart:
            cart[idx] -= 1
            if cart[idx] <= 0:
                del cart[idx]
    elif data.startswith("remove_"):
        if idx in cart:
            del cart[idx]

    user_carts[user_id] = cart
    text = generate_cart_text(user_id)
    markup = generate_cart_markup(user_id)
    try:
        bot.edit_message_text(chat_id=user_id, message_id=call.message.message_id, text=text, reply_markup=markup)
    except:
        bot.send_message(user_id, text, reply_markup=markup)

    try:
        bot.answer_callback_query(call.id)
    except:
        pass

# ----------------- оформление заказа -----------------
@bot.callback_query_handler(func=lambda c: c.data == "checkout")
def checkout(call):
    user = call.from_user
    user_id = user.id
    cart = user_carts.get(user_id, {})
    if not cart:
        try:
            bot.answer_callback_query(call.id, text="Ваша корзина пуста!")
        except:
            pass
        return

    username = f"@{user.username}" if user.username else ""
    full_name = f"{user.first_name} {user.last_name or ''}".strip()
    text = f"Новый заказ от {full_name} {username} (ID: {user_id}):\n"
    total = 0
    for idx, qty in cart.items():
        product = products[idx]
        subtotal = product['price'] * qty
        text += f"{product['name']} x{qty} — {subtotal} руб.\n"
        total += subtotal
    text += f"Итого: {total} руб."

    # кнопка ответить пользователю
    markup = types.InlineKeyboardMarkup()
    if user.username:
        markup.add(types.InlineKeyboardButton("Ответить пользователю", url=f"https://t.me/{user.username}"))

    bot.send_message(ADMIN_ID, text, reply_markup=markup)
    try:
        bot.answer_callback_query(call.id, text="Ваш заказ отправлен! Мы свяжемся с вами.")
    except:
        pass
    bot.send_message(user_id, "Ваш заказ отправлен! Спасибо за покупку.")
    user_carts[user_id] = {}

# ----------------- запуск бота -----------------
if __name__ == "__main__":
    print("Бот запущен и ждёт сообщений...")
    bot.send_message(ADMIN_ID, "Бот запущен!")
    bot.polling()