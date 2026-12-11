import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
import telebot.types as types
import random
from datetime import datetime
import calendar
from texts import *
from Config import *
from filmate_DDL import *
from filmate_DML import *
from filmate_DQL import *
import logging
import os

os.makedirs('logs', exist_ok=True)


logging.basicConfig(
    filename=os.path.join('logs', 'filmate.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding='utf-8'
)

Create_filmate_DataBase('Filmate')

Create_User_Table()
Create_Genre_Table()
Create_Movie_Table()
Create_Movie_Genre_Table()
Create_Favorite_Table()
Create_Subscription_Table()


API_TOKEN = db_config['token']

Base_URL = 'https://v3-cinemeta.strem.io'

bot = telebot.TeleBot(API_TOKEN)
hide_board = ReplyKeyboardRemove()
user_steps = dict()
all_pop_movies_user= {}
number_of_pop_movie = {}

all_latest_movie_user ={}
number_of_latest_movie = {}

all_movie_genre_user = {}
number_of_movie_genre = {}

all_search_movie = {}
number_of_search_movie = {}

f_movies = {}
f_series = {}

dynamic_pass = {}

subscriptions = {}

commands = {
    'start'             :   'start the bot',
    'help'              :   'show help mneu',
}



def add_months(date, months):
    month = date.month - 1 + months
    year = date.year + month // 12
    month = month % 12 + 1
    day = min(date.day, calendar.monthrange(year, month)[1])

    return date.replace(year=year, month=month, day=day)


def payment_gateway(cid):
    bot.send_message(cid, PAYMENT_TEXTS['enter_card_number'])
    user_steps[cid] = 'CN'
    logging.info(f"User {cid} started payment process")

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'CN')
def Cart_Number_handler(message):
    if len(message.text) == 16 and message.text.isdigit():
        cid = message.chat.id
        cart_number = message.text
        bot.send_message(cid, PAYMENT_TEXTS['enter_cvv2'])
        user_steps[cid] = 'CVV2'
    else:
        cid = message.chat.id
        bot.send_message(cid, PAYMENT_TEXTS['invalid_card_number'])
        logging.warning(f"User {cid} entered an invalid card number")
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'CVV2')
def cvv2_handler(message):
    
    if len(message.text) in [3 ,4] and message.text.isdigit():
        cid = message.chat.id
        cvv2 = message.text
        bot.send_message(cid, PAYMENT_TEXTS['enter_expiration_date'])
        user_steps[cid] = 'TE'
    else:
        cid = message.chat.id
        bot.send_message(cid, PAYMENT_TEXTS['invalid_cvv2'])
        logging.warning(f"User {cid} entered an invalid CVV2")
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'TE') 
def TE_handler(message):
    if len(message.text) == 5 and message.text[2] == '/':
        cid = message.chat.id
        TE = message.text
        dynamic_pass[cid] = random.randint(10000, 99999)
        bot.send_message(cid, f'{PAYMENT_TEXTS['dynamic_password']} : {dynamic_pass[cid]}')
        bot.send_message(cid, PAYMENT_TEXTS['enter_dynamic_password'])
        user_steps[cid] = 'dy_pass'
    else:
        cid = message.chat.id
        bot.send_message(cid, PAYMENT_TEXTS['invalid_expiration_date'])
        logging.warning(f"User {cid} entered an invalid expiration date")
@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'dy_pass') 
def dy_pass_handler(message):
    cid = message.chat.id
    if message.text == str(dynamic_pass.get(cid)):
        start_date = datetime.now()
        months = subscriptions[cid]['plan']
        end_date = add_months(start_date, months)

        subscriptions[cid]['start_date'] = start_date
        subscriptions[cid]['end_date'] = end_date
        subscriptions[cid]['status'] = 'active'

        Save_Subscription_Data(cid, start_date, end_date, 'active', f'{months}_month')
        logging.info(f"User {cid} successfully purchased a {months}-month subscription")

        bot.send_message(cid, PAYMENT_TEXTS['payment_successful'])
        user_steps.pop(cid)
        dynamic_pass.pop(cid)
    else:
        cid = message.chat.id
        bot.send_message(cid, PAYMENT_TEXTS['invalid_dynamic_password'])
        logging.warning(f"User {cid} entered an incorrect dynamic password")

def listener(messages):
    for m in messages:
        if m.content_type == 'text':
            print(str(m.chat.first_name) + " [" + str(m.chat.id) + "]: " + m.text)

bot.set_update_listener(listener)


@bot.message_handler(commands=['start'])
def keyboard_command(message):
    cid = message.chat.id
    logging.info(f"User {cid} started the bot")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(MAIN_MENU_TEXTS['movies'], MAIN_MENU_TEXTS['series'])
    keyboard.add(MAIN_MENU_TEXTS['favorites'])
    keyboard.add(MAIN_MENU_TEXTS['account'], MAIN_MENU_TEXTS['subscription'])
    bot.send_message(cid, MAIN_MENU_TEXTS['welcome'], reply_markup=keyboard)

@bot.message_handler(commands=['help'])
def help_command(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened help menu")
    text = 'Here is help menu\n'
    text += '================\n'
    for command, desc in commands.items():
        text += f'/{command} : {desc}\n'
    bot.send_message(cid, text)


@bot.message_handler(func=lambda message: message.text in [MAIN_MENU_TEXTS['movies']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} requested movies menu")

    subscription = Read_Subscription_Data_By_User_ID(cid)

    if (subscription is not None and subscription[2] == 'active' and datetime.now() < subscription[1]):
        keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
        keyboard.add(NAVIGATION_TEXTS['newest_movies'], NAVIGATION_TEXTS['popular_movies'])
        keyboard.add(NAVIGATION_TEXTS['movies_by_genre'])
        keyboard.add(NAVIGATION_TEXTS['back_to_main'], NAVIGATION_TEXTS['movie_search'])
        logging.info(f"User {cid} accessed movies menu with active subscription")
        bot.send_message(cid, NAVIGATION_TEXTS['movies_menu_title'], reply_markup=keyboard)
    else:
        logging.warning(f"User {cid} tried to access movies menu without active subscription")
        bot.send_message(cid, SUBSCRIPTION_TEXTS['no_subscription_message'])

@bot.message_handler(func=lambda message: message.text in MAIN_MENU_TEXTS['series'])
def series_handler(message):
    cid = message.chat.id
    bot.send_message(cid, NAVIGATION_TEXTS['series_coming_soon'])
    # keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    # keyboard.add('جدید ترین سریال ها ', 'سریال های محبوب')
    # keyboard.add('سریال بر اساس ژانر')
    # keyboard.add('بازگشت به منوی اصلی', 'جست و جوی سریال')
    # bot.send_message(cid,  'منوی سریال ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [MAIN_MENU_TEXTS['favorites']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened favorites menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('سریال های مورد علاقه ', NAVIGATION_TEXTS['favorite_movies'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  NAVIGATION_TEXTS['favorites_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [MAIN_MENU_TEXTS['account']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened account menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(NAVIGATION_TEXTS['account_info'], NAVIGATION_TEXTS['register'])
    keyboard.add(NAVIGATION_TEXTS['edit_account'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  NAVIGATION_TEXTS['account_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [MAIN_MENU_TEXTS['subscription']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened subscription menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(NAVIGATION_TEXTS['subscription_status'], NAVIGATION_TEXTS['subscription_plans'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  NAVIGATION_TEXTS['subscription_menu_title'], reply_markup=keyboard)

#بازگشت ها

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['back_to_main'])
def return_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to main menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(MAIN_MENU_TEXTS['movies'], MAIN_MENU_TEXTS['series'])
    keyboard.add(MAIN_MENU_TEXTS['favorites'])
    keyboard.add(MAIN_MENU_TEXTS['account'], MAIN_MENU_TEXTS['subscription'])
    bot.send_message(cid,  NAVIGATION_TEXTS['main_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['back_to_movies']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to movies menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(NAVIGATION_TEXTS['newest_movies'], NAVIGATION_TEXTS['popular_movies'])
    keyboard.add(NAVIGATION_TEXTS['movies_by_genre'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'], NAVIGATION_TEXTS['movie_search'])
    bot.send_message(cid,  NAVIGATION_TEXTS['movies_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به سریال ها'])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to series menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('جدید ترین سریال ها ', 'سریال های محبوب')
    keyboard.add('سریال بر اساس ژانر')
    keyboard.add('بازگشت به منوی اصلی', 'جست و جوی سریال')
    bot.send_message(cid,  'منوی سریال ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['back_to_favorites']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to favorites menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('سریال های مورد علاقه ', NAVIGATION_TEXTS['favorite_movies'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  NAVIGATION_TEXTS['favorites_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['back_to_account']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to account menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(NAVIGATION_TEXTS['account_info'], NAVIGATION_TEXTS['register'])
    keyboard.add(NAVIGATION_TEXTS['edit_account'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid, NAVIGATION_TEXTS['account_menu_title'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['back_to_subscription']])
def series_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} returned to subscription menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(NAVIGATION_TEXTS['buy_subscription'], NAVIGATION_TEXTS['subscription_plans'])
    keyboard.add(NAVIGATION_TEXTS['subscription_status'])
    keyboard.add(NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  NAVIGATION_TEXTS['subscription_menu_title'], reply_markup=keyboard)

#==============================================================================================
#زیر منوی فیلم ها

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['popular_movies'])
def popular_movies(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened popular movies")
    response = requests.get(Base_URL + '/catalog/movie/top.json')
    data = response.json()
    logging.info(f"Popular movies API response received for user {cid}")
    all_pop_movies_user[cid] = data['metas']

    for movie in all_pop_movies_user[cid]:
        rating = movie.get('imdb_rating') or 0.0

        movie_id = Save_Movie_Data(movie['name'], rating)
        logging.info(f"Movie '{movie['name']}' saved to database")

        for genre_name in movie['genre']:
            genre_id = Read_Genre_ID_By_Name(genre_name)

            if genre_id is not None:
                Save_Movie_Genre_Data(movie_id, genre_id)

    number_of_pop_movie[cid] = 0
    movie = all_pop_movies_user[cid][0]

    genre = '/'.join(movie['genre'])

    logging.info(f"Displaying popular movie '{movie['name']}' to user {cid}")
    bot.send_photo(cid, photo=movie['poster'], caption=f'{MOVIE_TEXTS['movie_name']} :{movie['name']}\n{MOVIE_TEXTS['release_year']}: {movie['year']}\n{MOVIE_TEXTS['genre']} {genre}\n{MOVIE_TEXTS['rating']} {movie['imdbRating']}', reply_markup=popular_movies_keyboard())

def popular_movies_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['next_page'], callback_data='popular_movies_next'),
               InlineKeyboardButton(MOVIE_TEXTS['previous_page'], callback_data='popular_movies_prev'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['add_to_favorites'], callback_data='favorite_pop_movies'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['more_details'], callback_data='more_details_pop_movies'),
               InlineKeyboardButton(MOVIE_TEXTS['watch_trailer'], callback_data='watch_trailer_pop_movies'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['popular_movies_next', 'popular_movies_prev', 'favorite_pop_movies', 'more_details_pop_movies', 'watch_trailer_pop_movies', 'back_to_pop_movie'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'popular_movies_next':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['next_page'])
        number_of_pop_movie[cid] += 1
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        logging.info(f"User {cid} moved to next popular movie: {movie['name']}")
        genre = '/'.join(movie['genre'])

        bot.edit_message_media(
        media=types.InputMediaPhoto(
        media=movie['poster'],
        caption=f'{MOVIE_TEXTS['movie_name']} :{movie['name']}\n{MOVIE_TEXTS['release_year']} : {movie['year']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['rating']} : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())
    elif data == 'popular_movies_prev':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['previous_page'])
        number_of_pop_movie[cid] -= 1
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        logging.info(f"User {cid} moved to previous popular movie: {movie['name']}")
        genre = '/'.join(movie['genre'])

        bot.edit_message_media(
        media=types.InputMediaPhoto(
        media=movie['poster'],
        caption=f'{MOVIE_TEXTS['movie_name']} :{movie['name']}\n{MOVIE_TEXTS['release_year']} : {movie['year']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['rating']} : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())
    elif data == 'favorite_pop_movies':

        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        if cid not in f_movies:
            f_movies[cid] = []

        if not any(fav['imdb_id'] == movie['imdb_id'] for fav in f_movies[cid]):
            movie_id = Read_Movie_ID_By_Name(movie['name'])

            if movie_id is not None:
                Save_Favorite_Data(cid, movie_id)
                logging.info(f"User {cid} added '{movie['name']}' to favorites")
                f_movies[cid].append(movie)
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites'])
            else:
                logging.warning(f"Movie '{movie['name']}' not found in database for user {cid}")
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_not_found_in_database'])
        else:
            logging.info(f"User {cid} tried to add an already favorited movie: {movie['name']}")
            bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites_last'])

    elif data == 'watch_trailer_pop_movies':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['trailer_callback']  )
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        
        movie_id = movie['imdb_id']
        logging.info(f"User {cid} requested trailer for movie {movie_id}")
        response_2 = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data_2 = response_2.json()
        logging.info(f"Trailer API response received for movie {movie_id}, user {cid}")
        meta_2 = data_2['meta']
        trailer_id = meta_2['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'
        def trailer_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['watch_trailer_youtube'], url=trailer_url))
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['back_to_popular_movies'] ,callback_data='back_to_pop_movie'))
            return markup
        bot.edit_message_caption(MOVIE_TEXTS['watch_trailer']  , cid, mid, reply_markup=trailer_keyboard())
        logging.info(f"Trailer link displayed for movie {movie_id} to user {cid}")
    elif data == 'back_to_pop_movie':
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        logging.info(f"User {cid} returned to popular movie: {movie['name']}")
        genre = '/'.join(movie['genre'])
        bot.answer_callback_query(call_id, NAVIGATION_TEXTS['popular_movies'])
        bot.edit_message_media(
            media=types.InputMediaPhoto(
                media=movie['poster'],
                caption=f'{MOVIE_TEXTS['movie_name']} :{movie['name']}\n{MOVIE_TEXTS['release_year']}: {movie['year']}\n{MOVIE_TEXTS['genre']}: {genre}\n{MOVIE_TEXTS['rating'] } : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())

    elif data == 'more_details_pop_movies':
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        logging.info(f"User {cid} requested details for movie: {movie['name']}")
        cast = '/'.join(movie['cast'])
        director = ''.join(movie['director'])
        writer = ''.join(movie['writer'])
        genre = '/'.join(movie['genre'])

        def pop_information_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['back_to_popular_movies'], callback_data='back_to_pop_movie'))
            return markup
        
        bot.answer_callback_query(call_id, MOVIE_TEXTS['details_callback'])
        bot.edit_message_caption(f'{MOVIE_TEXTS['movie_name']} : {movie['name']}\n{MOVIE_TEXTS['description']} : {movie['description']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['rating']} : {movie['imdbRating']}\n{MOVIE_TEXTS['runtime']} : {movie['runtime']}\n{MOVIE_TEXTS['release_year']} : {movie['year']}\n{MOVIE_TEXTS['country']} : {movie['country']}\n{MOVIE_TEXTS['cast']} : {cast}\n{MOVIE_TEXTS['director']} : {director}\n{MOVIE_TEXTS['writer']} : {writer}', cid, mid, reply_markup=pop_information_keyboard())
        

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['newest_movies'])
def latest_movie(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened latest movies")
    response = requests.get(Base_URL + '/catalog/movie/year.json')
    data = response.json()
    logging.info(f"Latest movies API response received for user {cid}")
    all_latest_movie_user[cid] = data['metas']

    for movie in all_latest_movie_user[cid]:
        rating = movie.get('imdb_rating') or 0.0

        movie_id = Save_Movie_Data(movie['name'], rating)
        logging.info(f"Latest movie '{movie['name']}' saved to database")

        for genre_name in movie['genres']:
            genre_id = Read_Genre_ID_By_Name(genre_name)

            if genre_id is not None:
                Save_Movie_Genre_Data(movie_id, genre_id)

    number_of_latest_movie[cid] = 0
    latest_movie = all_latest_movie_user[cid][0]
    genre = '/'.join(latest_movie['genres'])

    bot.send_photo(cid, photo=latest_movie['poster'], caption=f'{MOVIE_TEXTS['movie_name']} :{latest_movie['name']}\n{MOVIE_TEXTS['release_year']} : {latest_movie['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n', reply_markup=latest_movies_keyboard())

def latest_movies_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['next_page'], callback_data='latest_movies_next'),
               InlineKeyboardButton(MOVIE_TEXTS['previous_page']  , callback_data='latest_movies_prev'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['add_to_favorites'], callback_data='favorite_latest_movies'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['more_details'], callback_data='more_details_latest_movies'),
               InlineKeyboardButton(MOVIE_TEXTS['watch_trailer'], callback_data='watch_trailer_latest_movies'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['latest_movies_next', 'latest_movies_prev', 'favorite_latest_movies', 'more_details_latest_movies', 'watch_trailer_latest_movies', 'back_to_latest_movie', 'more_details_action_movie'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'latest_movies_next':
        bot.answer_callback_query(call.id, MOVIE_TEXTS['next_page'])
        number_of_latest_movie[cid] += 1
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        logging.info(f"User {cid} moved to next latest movie: {latest_movie['name']}")
        genre = '/'.join(latest_movie['genres'])

        bot.edit_message_media(
            media = types.InputMediaPhoto(
            media=latest_movie['poster'],
            caption=f'{MOVIE_TEXTS['movie_name']} :{latest_movie['name']}\n{MOVIE_TEXTS['release_year']} : {latest_movie['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard()
        )
    elif data == 'latest_movies_prev':
        bot.answer_callback_query(call.id, MOVIE_TEXTS['previous_page'])
        number_of_latest_movie[cid] -= 1
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        logging.info(f"User {cid} moved to previous latest movie: {latest_movie['name']}")
        genre = '/'.join(latest_movie['genres'])

        bot.edit_message_media(
            media = types.InputMediaPhoto(
                media=latest_movie['poster'],
                caption=f' {MOVIE_TEXTS['movie_name']} :{latest_movie['name']}\n{MOVIE_TEXTS['release_year']} : {latest_movie['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard()
        )
        
    elif data == 'favorite_latest_movies':
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        if cid not in f_movies:
            f_movies[cid] = []

        if not any(fav['imdb_id'] == latest_movie['imdb_id'] for fav in f_movies[cid]):
            movie_id = Read_Movie_ID_By_Name(latest_movie['name'])

            if movie_id is not None:
                Save_Favorite_Data(cid, movie_id)
                logging.info(f"User {cid} added '{latest_movie['name']}' to favorites")
                f_movies[cid].append(latest_movie)
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites'])
            else:
                logging.warning(f"Movie '{latest_movie['name']}' not found in database for user {cid}")
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_not_found_in_database'])
        else:
            logging.info(f"User {cid} tried to add an already favorited movie: {latest_movie['name']}")
            bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites_last'])

    elif data == 'more_details_latest_movies':
        bot.answer_callback_query(call_id)
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        logging.info(f"User {cid} requested details for latest movie: {latest_movie['name']}")

        cast = '/'.join(latest_movie['cast'])
        director = ''.join(latest_movie['director'])
        writer = ''.join(latest_movie['writer'])
        genre = '/'.join(latest_movie['genres'])

        def latest_information_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['back_to_latest_movies'],callback_data='back_to_latest_movie'))
            return markup

        bot.edit_message_caption(f'{MOVIE_TEXTS['movie_name']} {latest_movie['name']}\n{MOVIE_TEXTS['description']} {latest_movie['description']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['runtime']} {latest_movie['runtime']}\n{MOVIE_TEXTS['release_year']} {latest_movie['year']}\n{MOVIE_TEXTS['cast']} {cast}\n{MOVIE_TEXTS['director']} : {director}\n{MOVIE_TEXTS['writer']} {writer}', cid, mid, reply_markup=latest_information_keyboard())

    elif data == 'watch_trailer_latest_movies':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['trailer_callback'])
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]

        movie_id = latest_movie['imdb_id']
        logging.info(f"User {cid} requested trailer for latest movie {movie_id}")
        response_3 = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data_3 = response_3.json()
        logging.info(f"Trailer API response received for movie {movie_id}, user {cid}")
        meta_3 = data_3['meta']
        trailer_id = meta_3['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'

        def latest_trailer_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['watch_trailer_youtube'], url=trailer_url))
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['back_to_latest_movies'], callback_data='back_to_latest_movie'))
            return markup

        bot.edit_message_caption('تریلر فیلم', cid, mid, reply_markup=latest_trailer_keyboard())
        logging.info(f"Trailer link displayed for latest movie {movie_id} to user {cid}")

    elif data == 'back_to_latest_movie':
            bot.answer_callback_query(call_id, NAVIGATION_TEXTS['newest_movies'])
            latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
            logging.info(f"User {cid} returned to latest movie: {latest_movie['name']}")
            genre = '/'.join(latest_movie['genres'])
            bot.edit_message_media(
                media=types.InputMediaPhoto(
                    media=latest_movie['poster'],
                    caption=f'{MOVIE_TEXTS['movie_name']} :{latest_movie['name']}\n{MOVIE_TEXTS['release_year']} : {latest_movie['year']}\n{MOVIE_TEXTS['genre']} : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard())

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == MOVIE_GENRE_TEXTS['genre_menu_prompt'])
def movie_by_genre(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened movie genres menu")
    bot.send_message(cid, MOVIE_GENRE_TEXTS['genre_menu_prompt'], reply_markup=movie_by_genre_keyboard())

def movie_by_genre_keyboard():
    markup = InlineKeyboardMarkup()
    genres = Read_Genre_Data()
    for genre in genres:
        markup.add(InlineKeyboardButton(genre[1], callback_data=f'{genre[1]}_movies'))
    return markup

def back_movie_genres():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_button'] , callback_data='back_to_movie_genre'))
    return markup

def movie_genre_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['next_page'], callback_data='next_movie_genre'),
                InlineKeyboardButton(MOVIE_TEXTS['previous_page'], callback_data='prev_movie_genre'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['add_to_favorites'], callback_data='favorite_movie_genre'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['more_details'], callback_data='more_details_movie_genre'),
                InlineKeyboardButton(MOVIE_TEXTS['watch_trailer'], callback_data='watch_trailer_movie_genre'))
    markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_button'], callback_data='back_to_movie_genre'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data.endswith('_movies') or call.data in ['back_to_movie_genre', 'next_movie_genre', 'prev_movie_genre', 'favorite_movie_genre', 'more_details_movie_genre', 'watch_trailer_movie_genre', 'back_movie_genres'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    if data == 'back_to_movie_genre':
        bot.answer_callback_query(call_id, MOVIE_GENRE_TEXTS['genre_menu_prompt'])
        logging.info(f"User {cid} returned to movie genres menu")
        bot.delete_message(cid, mid)
        bot.send_message(cid, MOVIE_GENRE_TEXTS['genre_menu_prompt'], reply_markup=movie_by_genre_keyboard())

    elif data == 'back_movie_genres':
        bot.answer_callback_query(call_id, MOVIE_GENRE_TEXTS['back_button'])
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        logging.info(f"User {cid} returned to genre movie: {movie_genre['name']}")
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'{MOVIE_TEXTS['movie_name']} :{movie_genre['name']}\n{MOVIE_TEXTS['release_year']} : {movie_genre['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data.endswith('_movies'):
        genre_name = data.removesuffix('_movies')
        bot.answer_callback_query(call_id, f"{MOVIE_GENRE_TEXTS['genre_selected']} {genre_name}")
        logging.info(f"User {cid} selected movie genre: {genre_name}")
        response = requests.get(Base_URL + f'/catalog/movie/top/genre={genre_name}.json')
        data = response.json()
        logging.info(f"Genre movies API response received for user {cid}")
        all_movie_genre_user[cid] = data['metas']

        for movie in all_movie_genre_user[cid]:
            rating = movie.get('imdb_rating') or 0.0

            movie_id = Save_Movie_Data(movie['name'], rating)
            logging.info(f"Genre movie '{movie['name']}' saved to database")

            for genre_name in movie['genres']:
                genre_id = Read_Genre_ID_By_Name(genre_name)

                if genre_id is not None:
                    Save_Movie_Genre_Data(movie_id, genre_id)

        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])

        logging.info(f"Displaying genre movie '{movie_genre['name']}' to user {cid}")
        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f"{MOVIE_TEXTS['movie_name']} :{movie_genre['name']}\n{MOVIE_TEXTS['release_year']} : {movie_genre['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n"), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'next_movie_genre':
            bot.answer_callback_query(call_id, MOVIE_TEXTS['next_page'])
            number_of_movie_genre[cid] += 1
            movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
            logging.info(f"User {cid} moved to next genre movie: {movie_genre['name']}")
            genre = '/'.join(movie_genre['genres'])
    
            bot.edit_message_media(media=types.InputMediaPhoto(
                media=movie_genre['poster'],
                caption=f'{MOVIE_TEXTS['movie_name']} :{movie_genre['name']}\n{MOVIE_TEXTS['release_year']} : {movie_genre['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
            )

    elif data == 'prev_movie_genre':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['previous_page'])
        number_of_movie_genre[cid] -= 1
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        logging.info(f"User {cid} moved to previous genre movie: {movie_genre['name']}")
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'{MOVIE_TEXTS['movie_name']} :{movie_genre['name']}\n{MOVIE_TEXTS['release_year']} : {movie_genre['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'favorite_movie_genre':
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        if cid not in f_movies:
            f_movies[cid] = []

        if not any(fav['imdb_id'] == movie_genre['imdb_id'] for fav in f_movies[cid]):
            movie_id = Read_Movie_ID_By_Name(movie_genre['name'])

            if movie_id is not None:
                Save_Favorite_Data(cid, movie_id)
                logging.info(f"User {cid} added '{movie_genre['name']}' to favorites")
                f_movies[cid].append(movie_genre)
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites'])
            else:
                logging.warning(f"Movie '{movie_genre['name']}' not found in database for user {cid}")
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_not_found_in_database'])
        else:
            logging.info(f"User {cid} tried to add an already favorited movie: {movie_genre['name']}")
            bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites_last'])
        
    elif data == 'more_details_movie_genre':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['more_details'])

        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        logging.info(f"User {cid} requested details for genre movie: {movie_genre['name']}")

        cast = '/'.join(movie_genre['cast'])
        director = ''.join(movie_genre['director'])
        writer = ''.join(movie_genre['writer'])
        genre = '/'.join(movie_genre['genres'])

        def back_genres():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_button'],callback_data='back_movie_genres'))
            return markup

        bot.edit_message_caption(f'{MOVIE_TEXTS['movie_name']} : {movie_genre['name']}\n{MOVIE_TEXTS['description']} : {movie_genre['description']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['runtime']} : {movie_genre['runtime']}\n{MOVIE_TEXTS['release_year']} : {movie_genre['year']}\n{MOVIE_TEXTS['cast']} : {cast}\n{MOVIE_TEXTS['director']} : {director}\n{MOVIE_TEXTS['writer']} : {writer}', cid, mid, reply_markup=back_genres())
        
    elif data == 'watch_trailer_movie_genre':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['trailer_callback'] )
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]

        movie_id = movie_genre['id']
        logging.info(f"User {cid} requested trailer for genre movie {movie_id}")
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        logging.info(f"Trailer API response received for movie {movie_id}, user {cid}")
        meta = data['meta']
        trailer_id = meta['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'

        def trailer_movie_genre_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['watch_trailer_youtube'], url=trailer_url))
            markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_to_genres'], callback_data='back_movie_genres'))
            return markup

        bot.edit_message_caption(MOVIE_TEXTS['trailer_callback'], cid, mid, reply_markup=trailer_movie_genre_keyboard())
        logging.info(f"Trailer link displayed for genre movie {movie_id} to user {cid}")

#----------------------------------------------------------------------------------------------


def movie_search_keyboard_many():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['next_page'] , callback_data='next_movie_search'),
                InlineKeyboardButton(MOVIE_TEXTS['previous_page'], callback_data='prev_movie_search'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['add_to_favorites'], callback_data='favorite_movie_search'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['more_details'], callback_data='more_details_movie_search'),
                InlineKeyboardButton(MOVIE_TEXTS['watch_trailer'], callback_data='watch_trailer_movie_search'))
    return markup

def movie_search_keyboard_one():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['add_to_favorites'], callback_data='favorite_movie_search'))
    markup.add(InlineKeyboardButton(MOVIE_TEXTS['more_details'], callback_data='more_details_movie_search'),
                InlineKeyboardButton(MOVIE_TEXTS['watch_trailer'], callback_data='watch_trailer_movie_search'))
    return markup

def back_movie_search():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_to_genres'], callback_data='back_to_movie_search'))
    return markup

#-------------------------------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['movie_search'])
def movie_search(message):
    cid = message.chat.id
    logging.info(f"User {cid} started movie search")
    bot.send_message(cid, MOVIE_SEARCH_TEXTS['search_prompt'])
    user_steps[cid] = 'FN'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'FN')
def search_movie(message):
    cid = message.chat.id
    movie_name = message.text
    logging.info(f"User {cid} searched for movie: {movie_name}")
    response = requests.get(Base_URL + f'/catalog/movie/top/search={movie_name}.json')
    data = response.json()
    logging.info(f"Movie search API response received for user {cid}")
    all_search_movie[cid] = data['metas']

    for movie in all_search_movie[cid]:
        rating = movie.get('imdb_rating') or 0.0

        movie_id = Save_Movie_Data(movie['name'], rating)
        logging.info(f"Search result movie '{movie['name']}' saved to database")

        genres = movie.get('genre', [])
        
        for genre_name in genres:
            genre_id = Read_Genre_ID_By_Name(genre_name)

            if genre_id is not None:
                Save_Movie_Genre_Data(movie_id, genre_id)

    number_of_search_movie[cid] = 0
    user_steps.pop(cid)

    if len(all_search_movie[cid]) == 0:
        logging.warning(f"No movie found for search by user {cid}: {movie_name}")
        bot.send_message(cid, MOVIE_SEARCH_TEXTS['movie_not_found'])
    elif len(all_search_movie[cid]) == 1:
        all_movie = all_search_movie[cid][0]

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']
        
        genre = '/'.join(meta['genre'])

        logging.info(f"Displaying search result '{meta['name']}' to user {cid}")
        bot.send_photo(cid, photo=meta['poster'], caption=f' {MOVIE_TEXTS['movie_name']} :{meta['name']}\n{MOVIE_TEXTS['release_year']} : {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n', reply_markup=movie_search_keyboard_one())
        
    elif len(all_search_movie[cid]) > 1:
        all_movie = all_search_movie[cid][0]

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']

        genre = '/'.join(meta['genre'])

        logging.info(f"Displaying search result '{meta['name']}' to user {cid}")
        bot.send_photo(cid, photo=meta['poster'], caption=f'{MOVIE_TEXTS['movie_name']} :{meta['name']}\n{MOVIE_TEXTS['release_year']} : {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} : {genre}\n', reply_markup=movie_search_keyboard_many())


@bot.callback_query_handler(func=lambda call: call.data in ['next_movie_search', 'prev_movie_search', 'favorite_movie_search', 'more_details_movie_search', 'watch_trailer_movie_search', 'back_to_movie_search'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    if data == 'favorite_movie_search':
        all_movie = all_search_movie[cid][number_of_search_movie[cid]]
        if cid not in f_movies:
            f_movies[cid] = []

        if not any(fav['imdb_id'] == all_movie['imdb_id'] for fav in f_movies[cid]):
            movie_id = Read_Movie_ID_By_Name(all_movie['name'])

            if movie_id is not None:
                Save_Favorite_Data(cid, movie_id)
                logging.info(f"User {cid} added '{all_movie['name']}' to favorites")
                f_movies[cid].append(all_movie)
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites'])
            else:
                logging.warning(f"Movie '{all_movie['name']}' not found in database for user {cid}")
                bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_not_found_in_database'])
        else:
            logging.info(f"User {cid} tried to add an already favorited movie: {all_movie['name']}")
            bot.answer_callback_query(call_id, MOVIE_TEXTS['movie_added_to_favorites_last'])
            
    elif data == 'more_details_movie_search':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['more_details'])

        all_movie = all_search_movie[cid][number_of_search_movie[cid]]
        logging.info(f"User {cid} requested details for search movie: {all_movie['name']}")

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')                          
        data = response.json()
        meta = data['meta']
        cast = '/'.join(meta['cast'])
        director = ''.join(meta['director'])
        writer = ''.join(meta['writer'])
        genre = '/'.join(meta['genre'])

        bot.edit_message_caption(f'{MOVIE_TEXTS['movie_name']} : {meta['name']}\n{MOVIE_TEXTS['description']} : {meta['description']}\n{MOVIE_TEXTS['genre']} : {genre}\n{MOVIE_TEXTS['runtime']} {meta['runtime']}\n{MOVIE_TEXTS['release_year']} {meta['year']}\n{MOVIE_TEXTS['cast']} {cast}\n{MOVIE_TEXTS['director']} {director}\n{MOVIE_TEXTS['writer']} {writer}', cid, mid, reply_markup=back_movie_search())
            
    elif data == 'watch_trailer_movie_search':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['trailer_callback'])
        all_movie = all_search_movie[cid][number_of_search_movie[cid]]

        movie_id = all_movie['id']
        logging.info(f"User {cid} requested trailer for search movie {movie_id}")
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        logging.info(f"Trailer API response received for movie {movie_id}, user {cid}")
        meta = data['meta']
        trailer_id = meta['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'
    
        def trailer_movie_genre_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton(MOVIE_TEXTS['watch_trailer_youtube'], url=trailer_url))
            markup.add(InlineKeyboardButton(MOVIE_GENRE_TEXTS['back_button'], callback_data='back_to_movie_search'))
            return markup

        bot.edit_message_caption(MOVIE_TEXTS['trailer_callback'], cid, mid, reply_markup=trailer_movie_genre_keyboard())
        logging.info(f"Trailer link displayed for search movie {movie_id} to user {cid}")


    
    elif data == 'next_movie_search':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['next_page'])
        number_of_search_movie[cid] += 1
        all_movie = all_search_movie[cid][number_of_search_movie[cid]]
        logging.info(f"User {cid} moved to next search movie: {all_movie['name']}")

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']

        genre = '/'.join(meta['genre'])

        logging.info(f"Displaying search movie '{meta['name']}' to user {cid}")
        bot.edit_message_media(media=types.InputMediaPhoto(
            media=meta['poster'],
            caption=f'{MOVIE_TEXTS['movie_name']} {meta['name']}\n{MOVIE_TEXTS['release_year']} {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_search_keyboard_many()
        )

    elif data == 'prev_movie_search':
        bot.answer_callback_query(call_id, MOVIE_TEXTS['previous_page'])
        number_of_search_movie[cid] -= 1
        all_movie = all_search_movie[cid][number_of_search_movie[cid]]
        logging.info(f"User {cid} moved to previous search movie: {all_movie['name']}")

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']

        genre = '/'.join(meta['genre'])

        logging.info(f"Displaying search movie '{meta['name']}' to user {cid}")
        bot.edit_message_media(media=types.InputMediaPhoto(
            media=meta['poster'],
            caption=f'{MOVIE_TEXTS['movie_name']} {meta['name']}\n{MOVIE_TEXTS['release_year']} {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_search_keyboard_many()
        )
    elif data == 'back_to_movie_search':
        bot.answer_callback_query(call_id, MOVIE_SEARCH_TEXTS['back_to_movie_search'])
        all_movie = all_search_movie[cid][number_of_search_movie[cid]]
        logging.info(f"User {cid} returned to search movie: {all_movie['name']}")

        movie_id = all_movie['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']
        logging.info(f"Displaying search movie '{meta['name']}' again to user {cid}")

        genre = '/'.join(meta['genre'])

        if len(all_search_movie[cid]) == 1:
            bot.edit_message_media(media=types.InputMediaPhoto(
                media=meta['poster'],
                caption=f'{MOVIE_TEXTS['movie_name']} {meta['name']}\n{MOVIE_TEXTS['release_year']} {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_search_keyboard_one()
            )
        elif len(all_search_movie[cid]) > 1: 
            bot.edit_message_media(media=types.InputMediaPhoto(
                media=meta['poster'],
                caption=f'{MOVIE_TEXTS['movie_name']} {meta['name']}\n{MOVIE_TEXTS['release_year']} {meta['releaseInfo']}\n{MOVIE_TEXTS['genre']} {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_search_keyboard_many()
            )


#==============================================================================================
#زیر منوی سریال ها

@bot.message_handler(func=lambda message: message.text == 'سریال های محبوب')
def popular_series(message):
    cid = message.chat.id
    bot.send_message(cid, 'سریال های محبوب :', reply_markup=popular_series_keyboard())

def popular_series_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('صفحه بعد', callback_data='popular_series_next'),
               InlineKeyboardButton('صفحه قبل', callback_data='popular_series_prev'))
    markup.add(InlineKeyboardButton('افزودن به علاقه مندی ها', callback_data='favorite_series'))
    markup.add(InlineKeyboardButton('جزییات بیشتر', callback_data='more_details_series'),
               InlineKeyboardButton('مشاهده تریلر', callback_data='watch_trailer_series'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['popular_series_next', 'popular_series_prev', 'favorite_series', 'more_details_series', 'watch_trailer_series'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'popular_series_next':
        bot.answer_callback_query(call_id, 'صفحه بعد')
        bot.edit_message_text('سریال های صفحه بعدی', cid, mid, reply_markup=popular_series_keyboard())
    elif data == 'popular_series_prev':
        bot.answer_callback_query(call_id, 'صفحه قبل')
        bot.edit_message_text('سریال های صفحه قبلی', cid, mid, reply_markup=popular_series_keyboard())
    elif data == 'favorite_series':
        bot.answer_callback_query(call_id, 'سریال به فهرست علاقه مندی ها اضافه شد')
        bot.edit_message_text('سریال به فهرست علاقه مندی ها اضافه شد', cid, mid, reply_markup=popular_series_keyboard())
    elif data == 'more_details_series':
        bot.answer_callback_query(call_id, 'جزییات بیشتر سریال')
        bot.edit_message_text('جزییات بیشتر سریال', cid, mid, reply_markup=popular_series_keyboard())
    elif data == 'watch_trailer_series':
        bot.answer_callback_query(call_id, 'تریلر سریال')
        bot.edit_message_text('تریلر سریال', cid, mid, reply_markup=popular_series_keyboard())

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'جدید ترین سریال ها')
def latest_movie(message):
    cid = message.chat.id
    bot.send_message(cid, 'جدید ترین سریال ها :', reply_markup=latest_series_keyboard())

def latest_series_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('صفحه بعد', callback_data='latest_series_next'),
               InlineKeyboardButton('صفحه قبل', callback_data='latest_series_prev'))
    markup.add(InlineKeyboardButton('افزودن به علاقه مندی ها', callback_data='favorite_series'))
    markup.add(InlineKeyboardButton('جزییات بیشتر', callback_data='more_details_series'),
               InlineKeyboardButton('مشاهده تریلر', callback_data='watch_trailer_series'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['latest_series_next', 'latest_series_prev', 'favorite_series', 'more_details_series', 'watch_trailer_series'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'latest_series_next':
        bot.answer_callback_query(call.id, 'صفحه بعد')
        bot.edit_message_text('سریال های صفحه بعدی', cid, mid, reply_markup=latest_series_keyboard())
    elif data == 'latest_series_prev':
        bot.answer_callback_query(call.id, 'صفحه قبل')
        bot.edit_message_text('سریال های صفحه قبلی', cid, mid, reply_markup=latest_series_keyboard())
    elif data == 'favorite_series':
        bot.answer_callback_query(call_id, 'سریال به فهرست علاقه مندی ها اضافه شد')
        bot.edit_message_text('سریال به فهرست علاقه مندی ها اضافه شد', cid, mid, reply_markup=latest_series_keyboard())
    elif data == 'more_details_series':
        bot.answer_callback_query(call_id, 'جزییات بیشتر سریال')
        bot.edit_message_text('جزییات بیشتر سریال', cid, mid, reply_markup=latest_series_keyboard())
    elif data == 'watch_trailer_series':
        bot.answer_callback_query(call_id, 'تریلر سریال')
        bot.edit_message_text('تریلر سریال', cid, mid, reply_markup=latest_series_keyboard())

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'سریال بر اساس ژانر')
def movie_by_genre(message):
    cid = message.chat.id
    bot.send_message(cid, 'سریال بر اساس ژانر :', reply_markup=series_by_genre_keyboard())

def series_by_genre_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('اکشن', callback_data='action_series'),
               InlineKeyboardButton('علمی تخیلی', callback_data='science_fiction_series'))
    markup.add(InlineKeyboardButton('درام', callback_data='darama_series'))
    markup.add(InlineKeyboardButton('ماجراجویی', callback_data='adventure_series'),
               InlineKeyboardButton('ترسناک', callback_data='scary_series'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['action_series', 'science_fiction_series', 'darama_series', 'adventure_series', 'scary_series', 'back_genres_series'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    def back_genres_series():
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton('بازگشت به ژانر ها ', callback_data='back_genres_series'))
        return markup
    
    if data == 'back_genres_series':
        bot.answer_callback_query(call_id, 'سریال بر اساس ژانر')
        bot.edit_message_text('سریال بر اساس ژانر', cid, mid, reply_markup=series_by_genre_keyboard())
    elif data == 'action_series':
        bot.answer_callback_query(call.id, 'ژانر اکشن')
        bot.edit_message_text('سریال های اکشن', cid, mid, reply_markup=back_genres_series())
    elif data == 'science_fiction_series':
        bot.answer_callback_query(call.id, 'ژانر علمی تخیلی')
        bot.edit_message_text('سریال های علمی تخیلی', cid, mid, reply_markup=back_genres_series())
    elif data == 'darama_series':
            bot.answer_callback_query(call.id, 'ژانر درام')
            bot.edit_message_text('سریال های درام', cid, mid, reply_markup=back_genres_series())
    elif data == 'adventure_series':
        bot.answer_callback_query(call.id, 'ژانر ماجراجویی')
        bot.edit_message_text('سریال های ماجراجویی', cid, mid, reply_markup=back_genres_series())
    elif data == 'scary_series':
        bot.answer_callback_query(call.id, 'ژانر ترسناک')
        bot.edit_message_text('سریال های ترسناک', cid, mid, reply_markup=back_genres_series())

#----------------------------------------------------------------------------------------------


@bot.message_handler(func=lambda message: message.text == 'جست و جوی سریال')
def movie_search(message):
    cid = message.chat.id
    bot.send_message(cid, 'نام سریال مورد نظر را جست و جو کنید :')
    user_steps[cid] = 'SN'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'SN')

# @bot.callback_query_handler(func=lambda call: True)
# def callback_handler(call):
#     call_id = call.id
#     cid = call.message.chat.id
#     mid = call.message.message_id
#     data = call.data

#==============================================================================================
#زیر منوی علاقه مندی ها

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['favorite_movies'] )
def favorite_movies(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened favorites menu")
    favorites = Read_Favorite_Data_By_User_ID(cid)
    if favorites:
        text = '\n• '.join(film[1] for film in favorites)
        logging.info(f"Displaying {len(favorites)} favorite movies to user {cid}")
        bot.send_message(cid, f"{FAVORITES_TEXTS['favorite_movies_title']}\n{'• ' + text}\n{FAVORITES_TEXTS['delete_instruction']}", reply_markup=delete_from_favorite_movies(favorites))
    else:
        logging.info(f"User {cid} has no favorite movies")
        bot.send_message(cid,FAVORITES_TEXTS['empty_favorites'])

def delete_from_favorite_movies(favorite):
    markup = InlineKeyboardMarkup()
    for film in favorite:
        movie_id = film[0]
        movie_name = film[1]
        markup.add(InlineKeyboardButton(f"• {movie_name}", callback_data=f'favorite_movies_{movie_id}'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data.startswith('favorite_movies_'))
def delete_movie_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    movie_id = int(call.data.split('_')[-1])
    logging.info(f"User {cid} requested removal of favorite movie ID {movie_id}")
    Delete_Favorite_Data(cid, movie_id)
    logging.info(f"Movie ID {movie_id} removed from favorites of user {cid}")
    favorites = Read_Favorite_Data_By_User_ID(cid)
    logging.info(f"Updated favorites list retrieved for user {cid}: {len(favorites)} movies")
    bot.answer_callback_query(call_id, FAVORITES_TEXTS['movie_removed_from_favorites'])

    if favorites:
        text = '\n• '.join(film[1] for film in favorites)
        bot.edit_message_text(f"{FAVORITES_TEXTS['favorite_movies_title']}\n{'• ' + text}\n{FAVORITES_TEXTS['delete_instruction']}", cid, mid, reply_markup=delete_from_favorite_movies(favorites))
    else: 
        bot.edit_message_text(FAVORITES_TEXTS['empty_favorites'], cid, mid)

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'سریال های مورد علاقه')
def favorite_series(message):
    cid = message.chat.id
    bot.send_message(cid, NAVIGATION_TEXTS['series_coming_soon'])

# def delete_from_favorite_series():
#     markup = InlineKeyboardMarkup()
#     markup.add(InlineKeyboardButton('حذف از علاقه مندی ها', callback_data='delete_from_favorite_series'))
#     return markup

# @bot.callback_query_handler(func=lambda call: call.data in ['delete_from_favorite_series'])
# def callback_handler(call):
#     call_id = call.id
#     cid = call.message.chat.id
#     mid = call.message.message_id
#     data = call.data
#     if data == 'delete_from_favorite_series':
#         bot.answer_callback_query(call.id, 'حذف از علاقه مندی ها')
#         bot.edit_message_text('سریال مورد نظر رو برای حذف کردن انتخاب کن', cid, mid, reply_markup=None)

#==============================================================================================
#زیر منوی حساب کاربری

user_data = dict()

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['register']])
def user_name_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} started registration")

    user = Read_User_Data(cid)

    if user is None:
        user_data[cid] = dict()
        bot.send_message(cid, ACCOUNT_TEXTS['enter_full_name'])
        user_steps[cid] = 'UN'
    else:
        logging.warning(f"User {cid} tried to register but is already registered")
        bot.send_message(cid, ACCOUNT_TEXTS['already_registered'])
        user_steps.pop(cid)

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'UN')
def phone_number_handler(message):
    cid = message.chat.id
    if message.text.replace(' ', '').isalpha():
        user_data[cid]['name'] = message.text
        bot.send_message(cid, ACCOUNT_TEXTS['enter_phone_number'])
        user_steps[cid] = 'PN'
    else:
        logging.warning(f"User {cid} entered an invalid name")
        bot.send_message(cid, ACCOUNT_TEXTS['name_cannot_contain_numbers'])

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'PN')
def email_handler(message):
    cid = message.chat.id
    if message.text.startswith('09') and len(message.text) == 11 and message.text.isdigit():
        user_data[cid]['phone_number'] = message.text
        bot.send_message(cid, ACCOUNT_TEXTS['enter_email'])
        user_steps[cid] = 'EM'
    else:
        logging.warning(f"User {cid} entered an invalid phone number")
        bot.send_message(cid, ACCOUNT_TEXTS['invalid_phone_number'])

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'EM')
def confirm_loggin(message):
    cid = message.chat.id
    if message.text[-10:] == '@gmail.com':
        user_data[cid]['email'] = message.text
        bot.send_message(cid, ACCOUNT_TEXTS['registration_completed'])
        user_steps.pop(cid)

        Save_User_Data(cid, user_data[cid]['name'], user_data[cid]['phone_number'], user_data[cid]['email'])
        logging.info(f"User {cid} successfully registered")
        user_data.pop(cid)
    else:
        logging.warning(f"User {cid} entered an invalid email")
        bot.send_message(cid, ACCOUNT_TEXTS['invalid_email'] )

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['account_info']])
def user_info_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened account information")

    user = Read_User_Data(cid)

    if user is not None:
        logging.info(f"Displaying account information to user {cid}")
        bot.send_message(cid, f"{ACCOUNT_TEXTS['your_name']} : {user[1]}\n{ACCOUNT_TEXTS['your_phone_number']} {user[2]}\n{ACCOUNT_TEXTS['your_email']} {user[3]}")
    else:
        logging.warning(f"User {cid} requested account information without being registered")
        bot.send_message(cid, ACCOUNT_TEXTS['not_registered'])

@bot.message_handler(func=lambda message: message.text in [NAVIGATION_TEXTS['edit_account']])
def edit_handler(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened account edit menu")
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(ACCOUNT_TEXTS['change_phone_number'], ACCOUNT_TEXTS['change_name'])
    keyboard.add(ACCOUNT_TEXTS['change_email'])
    keyboard.add(NAVIGATION_TEXTS['back_to_account'], NAVIGATION_TEXTS['back_to_main'])
    bot.send_message(cid,  ACCOUNT_TEXTS['edit_information_prompt'], reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in [ACCOUNT_TEXTS['change_name'], ACCOUNT_TEXTS['change_phone_number'], ACCOUNT_TEXTS['change_email']])
def edit_info_handler(mesaage):
    text = mesaage.text
    if text == ACCOUNT_TEXTS['change_name']:
        logging.info(f"User {mesaage.chat.id} selected name editing")
        cid = mesaage.chat.id
        user = Read_User_Data(cid)

        if user is not None:
            logging.info(f"User {cid} started changing account name")
            bot.send_message(cid, ACCOUNT_TEXTS['enter_new_name'])
            user_steps[cid] = 'NUN'
        else:
            cid = mesaage.chat.id
            logging.warning(f"Unregistered user {cid} tried to change account name")
            bot.send_message(cid, ACCOUNT_TEXTS['not_registered'])
                
    @bot.message_handler(func=lambda mesaage: user_steps.get(mesaage.chat.id) == 'NUN')
    def new_name(mesaage):
        if mesaage.text.replace(' ', '').isalpha():
            cid = mesaage.chat.id

            Update_User_Name(mesaage.text, cid)
            logging.info(f"User {cid} successfully updated account name")

            bot.send_message(cid, ACCOUNT_TEXTS['new_name_registered'])
            user_steps.pop(cid)

        else:
            cid = mesaage.chat.id
            logging.warning(f"User {cid} entered an invalid new name")
            bot.send_message(cid, ACCOUNT_TEXTS['name_cannot_contain_numbers'])
        

    if text == ACCOUNT_TEXTS['change_phone_number']:
        logging.info(f"User {mesaage.chat.id} selected phone number editing")
        cid = mesaage.chat.id

        user = Read_User_Data(cid)

        if user is not None:
            logging.info(f"User {cid} started changing phone number")
            bot.send_message(cid, ACCOUNT_TEXTS['enter_new_phone_number'])
            user_steps[cid] = 'NPHN'
        else:
            cid = mesaage.chat.id
            logging.warning(f"Unregistered user {cid} tried to change phone number")
            bot.send_message(cid, ACCOUNT_TEXTS['not_registered'])
    @bot.message_handler(func=lambda mesaage: user_steps.get(mesaage.chat.id) == 'NPHN')
    def new_phone_number(mesaage):
        if mesaage.text.startswith('09') and len(mesaage.text) == 11 and mesaage.text.isdigit():
            cid = mesaage.chat.id

            Update_User_Phone_Number(mesaage.text, cid)
            logging.info(f"User {cid} successfully updated phone number")

            bot.send_message(cid, ACCOUNT_TEXTS['new_phone_registered'])
            user_steps.pop(cid)
        else:
            cid = mesaage.chat.id
            logging.warning(f"User {cid} entered an invalid new phone number")
            bot.send_message(cid, ACCOUNT_TEXTS['invalid_phone_number'])


    if text == ACCOUNT_TEXTS['change_email']: 
        logging.info(f"User {mesaage.chat.id} selected email editing")
        cid = mesaage.chat.id

        user = Read_User_Data(cid)

        if user is not None:
            logging.info(f"User {cid} started changing email")
            bot.send_message(cid, ACCOUNT_TEXTS['enter_new_email'])
            user_steps[cid] = 'NEM'
        else:
            cid = mesaage.chat.id
            logging.warning(f"Unregistered user {cid} tried to change email")
            bot.send_message(cid, ACCOUNT_TEXTS['not_registered'])
    @bot.message_handler(func=lambda mesaage: user_steps.get(mesaage.chat.id) == 'NEM')
    def new_email_number(mesaage):
        cid = mesaage.chat.id
        if mesaage.text[-10:] == '@gmail.com':

            Update_User_Email(mesaage.text, cid)
            logging.info(f"User {cid} successfully updated email")

            bot.send_message(cid, ACCOUNT_TEXTS['new_email_registered'])
            user_steps.pop(cid)
        else:
            cid = mesaage.chat.id
            logging.warning(f"User {cid} entered an invalid new email")
            bot.send_message(cid, ACCOUNT_TEXTS['invalid_email'])
#==============================================================================================
#زیر منوی اشتراک

def Has_Active_Subscription(user_id):
    subscription_data = Read_Subscription_Data_By_User_ID(user_id)

    if subscription_data is not None:
        end_date = subscription_data[1]
        status = subscription_data[2]

        if status == 'active' and end_date > datetime.now():
            return True

    return False

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['subscription_plans'])
def subscription(message):
    cid = message.chat.id
    logging.info(f"User {cid} opened subscription plans")
    if Read_User_Data(cid) is not None:
        if Has_Active_Subscription(cid):
            logging.info(f"User {cid} already has an active subscription")
            bot.send_message(cid, SUBSCRIPTION_TEXTS['already_have_active_subscription'])
            return
        logging.info(f"Displaying subscription plans to user {cid}")
        bot.send_message(cid, SUBSCRIPTION_TEXTS['plans_prompt'], reply_markup=subscription_keyboard())
    else:
        logging.warning(f"Unregistered user {cid} tried to access subscription plans")
        bot.send_message(cid, SUBSCRIPTION_TEXTS['not_registered'])

def subscription_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['one_month'], callback_data='sub_one_month'),
               InlineKeyboardButton(SUBSCRIPTION_TEXTS['three_months'], callback_data='sub_three_month'))
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['six_months'], callback_data='sub_six_month'))
    return markup

def one_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['confirm_purchase'], callback_data='confirm_purchase_one_subscription'))
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['back_button'], callback_data='back_sub'))
    return markup

def three_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['confirm_purchase'], callback_data='confirm_purchase_three_subscription'))
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['back_button'], callback_data='back_sub'))
    return markup

def six_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['confirm_purchase'], callback_data='confirm_purchase_six_subscription'))
    markup.add(InlineKeyboardButton(SUBSCRIPTION_TEXTS['back_button'], callback_data='back_sub'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['sub_one_month', 'sub_three_month', 'sub_six_month', 'confirm_purchase_one_subscription', 'confirm_purchase_three_subscription', 'confirm_purchase_six_subscription', 'back_sub'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'back_sub':
        bot.answer_callback_query(call_id, SUBSCRIPTION_TEXTS['subscription_menu_callback'])
        logging.info(f"User {cid} returned to subscription plans")
        bot.edit_message_text(SUBSCRIPTION_TEXTS['plans_callback'], cid, mid, reply_markup=subscription_keyboard())
    elif data == 'sub_one_month':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['one_month_callback'])
        logging.info(f"User {cid} selected one-month subscription")
        bot.edit_message_text(SUBSCRIPTION_TEXTS['one_month_price'], cid, mid, reply_markup=one_subscription_price_keyboard())
        subscriptions[cid] = {
            'plan': 1,
            'start_date': None,
            'end_date': None,
            'status': 'pending'
        }
    elif data == 'sub_three_month':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['three_months_callback'])
        logging.info(f"User {cid} selected three-month subscription")
        bot.edit_message_text(SUBSCRIPTION_TEXTS['three_months_price'], cid, mid, reply_markup=three_subscription_price_keyboard())
        subscriptions[cid] = {
            'plan': 3,
            'start_date': None,
            'end_date': None,
            'status': 'pending'
        }
    elif data == 'sub_six_month':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['six_months_callback'])
        logging.info(f"User {cid} selected six-month subscription")
        bot.edit_message_text(SUBSCRIPTION_TEXTS['six_months_price'], cid, mid, reply_markup=six_subscription_price_keyboard())
        subscriptions[cid] = {
            'plan': 6,
            'start_date': None,
            'end_date': None,
            'status': 'pending'
        }


    elif data == 'confirm_purchase_one_subscription':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['buy_one_month'])
        logging.info(f"User {cid} confirmed one-month subscription purchase")
        payment_gateway(cid)

    elif data == 'confirm_purchase_three_subscription':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['buy_three_months'])
        logging.info(f"User {cid} confirmed three-month subscription purchase")
        payment_gateway(cid)

    elif data == 'confirm_purchase_six_subscription':
        bot.answer_callback_query(call.id, SUBSCRIPTION_TEXTS['buy_six_months'])
        logging.info(f"User {cid} confirmed six-month subscription purchase")
        payment_gateway(cid)

#----------------------------------------------------------------------------------------------
# زیر منوی وضعیت اشتراک

@bot.message_handler(func=lambda message: message.text == NAVIGATION_TEXTS['subscription_status'])
def subscription_status(message):
    cid = message.chat.id
    logging.info(f"User {cid} checked subscription status")

    subscription = Read_Subscription_Data_By_User_ID(cid)

    if subscription and subscription[2] == 'active':
        logging.info(f"User {cid} has an active subscription")

        start_date = subscription[0]
        end_date = subscription[1]
        plan = subscription[3]

        plan_names = {
            '1_month': SUBSCRIPTION_TEXTS['one_month_plan'] ,
            '3_month': SUBSCRIPTION_TEXTS['three_months_plan'],
            '6_month': SUBSCRIPTION_TEXTS['six_months_plan']
        }

        remaining = end_date - datetime.now()

        if remaining.total_seconds() > 0:
            logging.info(f"User {cid} subscription is still valid")
            status_text = SUBSCRIPTION_TEXTS['active_status']
            remaining_text = SUBSCRIPTION_TEXTS['remaining_days'].format(remaining.days)
        else:
            status_text = SUBSCRIPTION_TEXTS['expired_status']
            remaining_text = SUBSCRIPTION_TEXTS['subscription_ended']

        bot.send_message(cid, f"{SUBSCRIPTION_TEXTS['your_subscription_status']}\n\n{SUBSCRIPTION_TEXTS['status_label']} {status_text}\n{SUBSCRIPTION_TEXTS['plan_label']} {plan_names[plan]}\n{SUBSCRIPTION_TEXTS['start_date_label']} {start_date.strftime('%Y/%m/%d')}\n{SUBSCRIPTION_TEXTS['end_date_label']} {end_date.strftime('%Y/%m/%d')}\n{SUBSCRIPTION_TEXTS['remaining_time_label']} {remaining_text}")
    else:
        logging.warning(f"User {cid} has no active subscription")
        bot.send_message(cid, SUBSCRIPTION_TEXTS['no_active_subscription'])

#==============================================================================================

bot.infinity_polling()