import telebot
import btns
import db
from db import register

bot = telebot.TeleBot('')

@bot.message_handler(commands=['start'])
def start(message):


    user_id = message.from_user.id
    user_name = db.get_name(user_id)
    language = db.check_language(user_id)
    if language:

        if db.check_user(user_id):
            if language == 'rus':
                bot.send_message(user_id, f'Добро пожаловать, {user_name}!', reply_markup=telebot.types.ReplyKeyboardRemove())
            elif language == 'eng':
                bot.send_message(user_id, f'Hi, {user_name}!', reply_markup=telebot.types.ReplyKeyboardRemove())
        else:
            if language == 'rus':
                bot.send_message(user_id, 'Привет, как тебя зовут?',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
                bot.register_next_step_handler(message, get_name)
            elif language == 'eng':

                bot.send_message(user_id, 'Hello, what is your name?',
                             reply_markup=telebot.types.ReplyKeyboardRemove())
                bot.register_next_step_handler(message, get_name)
    else:
        bot.send_message(user_id, 'Выберите язык:\nChoose language:', reply_markup=btns.language_button())



def get_name(message):
    user_id = message.from_user.id
    user_name = message.text
    language = db.check_language(user_id)

    if language == 'rus':
        bot.send_message(user_id, f'Приятно познакомиться, {user_name}!\nОтправьте свой номер телефона📞:',
                         reply_markup=btns.num_button())
        bot.register_next_step_handler(message, get_num, user_name)
    elif language == 'eng':
        bot.send_message(user_id, f'Nice to meet you, {user_name}!\nPlease send your contact information📞:',
                         reply_markup=btns.num_button())
        bot.register_next_step_handler(message, get_num, user_name)

def get_num(message, user_name):
    user_id = message.from_user.id
    language = db.check_language(user_id)
    if language == 'rus':
        if message.contact:
            phone_number = message.contact.phone_number
            bot.send_message(user_id, 'Отправьте локацию по кнопке', reply_markup=btns.loc_button())

            bot.register_next_step_handler(message, get_location, user_name, phone_number)
        else:
            bot.send_message(user_id, 'Пожалуйста, используйте кнопку для отправки номера')
            bot.register_next_step_handler(message, get_num, user_name)
    elif language == 'eng':
        if message.contact:
            phone_number = message.contact.phone_number
            bot.send_message(user_id, 'Send your location', reply_markup=btns.loc_button())
            bot.register_next_step_handler(message, get_location, user_name, phone_number)
        else:
            bot.send_message(user_id, 'Please, use the button for sending contact information!')
            bot.register_next_step_handler(message, get_num, user_name)

def get_location(message, user_name, phone_number):
    user_id = message.from_user.id
    location_latitude = message.location.latitude
    longitude = message.location.longitude
    register(user_id, user_name, phone_number, location_latitude, longitude)
    language = db.check_language(user_id)
    if language == 'rus':
        bot.send_message(user_id, 'Вы зарегистрированы!')
    elif language == 'eng':
        bot.send_message(user_id, 'You are register!')
    start(message)


@bot.callback_query_handler(func=lambda call: True)
def add_language(call):
    user_id = call.from_user.id
    db.choose_language(user_id, call.data)
    language = db.check_language(user_id)
    if language == 'rus':
        bot.send_message(user_id, 'Язык  сохранен!')
    elif language == 'eng':
        bot.send_message(user_id, 'Language saved!')

bot.polling(non_stop=True)