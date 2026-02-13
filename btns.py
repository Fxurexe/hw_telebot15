from telebot import types

def num_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton(text="Отправить номер телефона📞", request_contact=True)
    kb.add(btn)
    return kb

def loc_button():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    but1 = types.KeyboardButton(text="Отправить локацию", request_location=True)
    kb.add(but1)
    return kb

def language_button():
    kb = types.InlineKeyboardMarkup()
    but1 = types.InlineKeyboardButton(text='English', callback_data='eng')
    but2 = types.InlineKeyboardButton(text='Русский', callback_data='rus')
    kb.row(but1, but2)
    return kb