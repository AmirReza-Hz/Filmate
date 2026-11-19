import telebot
import requests
from telebot.types import ReplyKeyboardMarkup, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
import telebot.types as types

API_TOKEN = '8882717413:AAFfzp97k5-NIEiUgPpfdIAwZWGMRJHc9XE'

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
f_movies = {}
f_series = {}

commands = {
    'start'             :   'start the bot',
    'help'              :   'show help mneu',
    'keyboard'          :   'show sample reply keyboard',
    'get_info'          :   'get user information',
    'get_full_name'     :   'get full username'
}

def listener(messages):
    for m in messages:
        if m.content_type == 'text':
            print(str(m.chat.first_name) + " [" + str(m.chat.id) + "]: " + m.text)

bot.set_update_listener(listener)


@bot.message_handler(commands=['start'])
def keyboard_command(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('فیلم ها', 'سریال ها')
    keyboard.add('علاقه مندی ها')
    keyboard.add('حساب کاربری', 'اشتراک')
    bot.send_message(cid, 'به ربات فیلم و سریال خوش اومدی \n از بین گزینه های زیر یکی رو انتخاب کن', reply_markup=keyboard)

@bot.message_handler(commands=['help'])
def help_command(message):
    cid = message.chat.id
    text = 'Here is help menu\n'
    text += '================\n'
    for command, desc in commands.items():
        text += f'/{command} : {desc}\n'
    bot.send_message(cid, text)


@bot.message_handler(func=lambda message: message.text in ['فیلم ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('جدید ترین فیلم ها ', 'فیلم های محبوب')
    keyboard.add('فیلم بر اساس ژانر')
    keyboard.add('بازگشت به منوی اصلی', 'جست و جوی فیلم')
    bot.send_message(cid,  'منوی فیلم ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['سریال ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('جدید ترین سریال ها ', 'سریال های محبوب')
    keyboard.add('سریال بر اساس ژانر')
    keyboard.add('بازگشت به منوی اصلی', 'جست و جوی سریال')
    bot.send_message(cid,  'منوی سریال ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['علاقه مندی ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('سریال های مورد علاقه ', 'فیلم های مورد علاقه')
    keyboard.add('بازگشت به منوی اصلی')
    bot.send_message(cid,  'منوی علاقه مندی ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['حساب کاربری'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('اطلاعات حساب ', 'ثبت نام')
    keyboard.add('ویرایش اطلاعات')
    keyboard.add('بازگشت به منوی اصلی',)
    bot.send_message(cid,  'منوی حساب کاربری : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['اشتراک'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('وضعیت اشتراک ', 'پلن های اشتراک')
    keyboard.add('بازگشت به منوی اصلی',)
    bot.send_message(cid,  'منوی اشتراک : ', reply_markup=keyboard)

#بازگشت ها

@bot.message_handler(func=lambda message: message.text == 'بازگشت به منوی اصلی')
def return_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('فیلم ها', 'سریال ها ')
    keyboard.add('علاقه مندی ها ')
    keyboard.add('حساب کاربری', 'اشتراک')
    bot.send_message(cid,  'منوی اصلی : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به فیلم ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('جدید ترین فیلم ها ', 'فیلم های محبوب')
    keyboard.add('فیلم بر اساس ژانر')
    keyboard.add('بازگشت به منوی اصلی', 'جست و جوی فیلم')
    bot.send_message(cid,  'منوی فیلم ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به سریال ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('جدید ترین سریال ها ', 'سریال های محبوب')
    keyboard.add('سریال بر اساس ژانر')
    keyboard.add('بازگشت به منوی اصلی', 'جست و جوی سریال')
    bot.send_message(cid,  'منوی سریال ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به علاقه مندی ها'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('سریال های مورد علاقه ', 'فیلم های مورد علاقه')
    keyboard.add('حذف از علاقه مندی ها')
    keyboard.add('بازگشت به منوی اصلی')
    bot.send_message(cid,  'منوی علاقه مندی ها : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به حساب کاربری'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('اطلاعات حساب ', 'ثبت نام')
    keyboard.add('ویرایش اطلاعات')
    keyboard.add('بازگشت به منوی اصلی',)
    bot.send_message(cid,  'منوی حساب کاربری : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['بازگشت به اشتراک'])
def series_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('خرید اشتراک ', 'پلن های اشتراک')
    keyboard.add('وضعیت اشتراک')
    keyboard.add('بازگشت به منوی اصلی',)
    bot.send_message(cid,  'منوی اشتراک : ', reply_markup=keyboard)

#==============================================================================================
#زیر منوی فیلم ها

@bot.message_handler(func=lambda message: message.text == 'فیلم های محبوب')
def popular_movies(message):
    cid = message.chat.id
    response = requests.get(Base_URL + '/catalog/movie/top.json')
    data = response.json()
    all_pop_movies_user[cid] = data['metas']
    number_of_pop_movie[cid] = 0
    movie = all_pop_movies_user[cid][0]
    genre = '/'.join(movie['genre'])

    bot.send_photo(cid, photo=movie['poster'], caption=f'نام فیلم :{movie['name']}\nسال انتشار : {movie['year']}\nژانر : {genre}\nامتیاز : {movie['imdbRating']}', reply_markup=popular_movies_keyboard())

def popular_movies_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('صفحه بعد', callback_data='popular_movies_next'),
               InlineKeyboardButton('صفحه قبل', callback_data='popular_movies_prev'))
    markup.add(InlineKeyboardButton('افزودن به علاقه مندی ها', callback_data='favorite_pop_movies'))
    markup.add(InlineKeyboardButton('جزییات بیشتر', callback_data='more_details_pop_movies'),
               InlineKeyboardButton('مشاهده تریلر', callback_data='watch_trailer_pop_movies'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['popular_movies_next', 'popular_movies_prev', 'favorite_pop_movies', 'more_details_pop_movies', 'watch_trailer_pop_movies', 'back_to_pop_movie'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'popular_movies_next':
        bot.answer_callback_query(call_id, 'صفحه بعد')
        number_of_pop_movie[cid] += 1
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        genre = '/'.join(movie['genre'])

        bot.edit_message_media(
        media=types.InputMediaPhoto(
        media=movie['poster'],
        caption=f'نام فیلم :{movie['name']}\nسال انتشار : {movie['year']}\nژانر : {genre}\nامتیاز : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())
    elif data == 'popular_movies_prev':
        bot.answer_callback_query(call_id, 'صفحه قبل')
        number_of_pop_movie[cid] -= 1
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        genre = '/'.join(movie['genre'])

        bot.edit_message_media(
        media=types.InputMediaPhoto(
        media=movie['poster'],
        caption=f'نام فیلم :{movie['name']}\nسال انتشار : {movie['year']}\nژانر : {genre}\nامتیاز : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())
    elif data == 'favorite_pop_movies':
        bot.answer_callback_query(call_id, 'فیلم به فهرست علاقه مندی ها اضافه شد')
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        if cid not in f_movies:
            f_movies[cid] = []
        f_movies[cid].append(movie['name'])

    elif data == 'watch_trailer_pop_movies':
        bot.answer_callback_query(call_id, 'تریلر فیلم')
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        
        movie_id = movie['imdb_id']
        response_2 = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data_2 = response_2.json()
        meta_2 = data_2['meta']
        trailer_id = meta_2['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'
        def trailer_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('مشاهده تریلر در یوتیوب', url=trailer_url))
            markup.add(InlineKeyboardButton('بازگشت به فیلم های محبوب',callback_data='back_to_pop_movie'))
            return markup
        bot.edit_message_caption('مشاهده تریلر', cid, mid, reply_markup=trailer_keyboard())
    elif data == 'back_to_pop_movie':
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        genre = '/'.join(movie['genre'])
        bot.answer_callback_query(call_id, 'فیلم های محبوب')
        bot.edit_message_media(
            media=types.InputMediaPhoto(
                media=movie['poster'],
                caption=f'نام فیلم :{movie['name']}\nسال انتشار : {movie['year']}\nژانر : {genre}\nامتیاز : {movie['imdbRating']}'), chat_id=cid, message_id=mid, reply_markup=popular_movies_keyboard())

    elif data == 'more_details_pop_movies':
        movie = all_pop_movies_user[cid][number_of_pop_movie[cid]]
        cast = '/'.join(movie['cast'])
        director = ''.join(movie['director'])
        writer = ''.join(movie['writer'])
        genre = '/'.join(movie['genre'])

        def pop_information_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('بازگشت به فیلم های محبوب',callback_data='back_to_pop_movie'))
            return markup
        
        bot.answer_callback_query(call_id, 'جزییات بیشتر فیلم')
        bot.edit_message_caption(f'نام فیلم : {movie['name']}\nتوضیحات : {movie['description']}\nژانر : {genre}\nامتیاز : {movie['imdbRating']}\nمدت زمان فیلم : {movie['runtime']}\nسال انتشار : {movie['year']}\nکشور سازنده : {movie['country']}\nبازیگران : {cast}\nکارگردان : {director}\nنویسنده : {writer}', cid, mid, reply_markup=pop_information_keyboard())
        

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'جدید ترین فیلم ها')
def latest_movie(message):
    cid = message.chat.id
    response = requests.get(Base_URL + '/catalog/movie/year.json')
    data = response.json()
    all_latest_movie_user[cid] = data['metas']
    number_of_latest_movie[cid] = 0
    latest_movie = all_latest_movie_user[cid][0]
    genre = '/'.join(latest_movie['genres'])

    bot.send_photo(cid, photo=latest_movie['poster'], caption=f'نام فیلم :{latest_movie['name']}\nسال انتشار : {latest_movie['releaseInfo']}\nژانر : {genre}\n', reply_markup=latest_movies_keyboard())

def latest_movies_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('صفحه بعد', callback_data='latest_movies_next'),
               InlineKeyboardButton('صفحه قبل', callback_data='latest_movies_prev'))
    markup.add(InlineKeyboardButton('افزودن به علاقه مندی ها', callback_data='favorite_latest_movies'))
    markup.add(InlineKeyboardButton('جزییات بیشتر', callback_data='more_details_latest_movies'),
               InlineKeyboardButton('مشاهده تریلر', callback_data='watch_trailer_latest_movies'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['latest_movies_next', 'latest_movies_prev', 'favorite_latest_movies', 'more_details_latest_movies', 'watch_trailer_latest_movies', 'back_to_latest_movie', 'more_details_action_movie'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'latest_movies_next':
        bot.answer_callback_query(call.id, 'صفحه بعد')
        number_of_latest_movie[cid] += 1
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        genre = '/'.join(latest_movie['genres'])
        print(latest_movie['name'])

        bot.edit_message_media(
            media = types.InputMediaPhoto(
            media=latest_movie['poster'],
            caption=f'نام فیلم :{latest_movie['name']}\nسال انتشار : {latest_movie['releaseInfo']}\nژانر : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard()
        )
    elif data == 'latest_movies_prev':
        bot.answer_callback_query(call.id, 'صفحه قبل')
        number_of_latest_movie[cid] -= 1
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        genre = '/'.join(latest_movie['genres'])

        bot.edit_message_media(
            media = types.InputMediaPhoto(
                media=latest_movie['poster'],
                caption=f'نام فیلم :{latest_movie['name']}\nسال انتشار : {latest_movie['releaseInfo']}\nژانر : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard()
        )
        
    elif data == 'favorite_latest_movies':
        bot.answer_callback_query(call_id, 'فیلم به فهرست علاقه مندی ها اضافه شد')
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
        if cid not in f_movies:
            f_movies[cid] = []
        f_movies[cid].append(latest_movie['name'])

    elif data == 'more_details_latest_movies':
        bot.answer_callback_query(call_id, 'جزییات بیشتر فیلم')
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
    
        cast = '/'.join(latest_movie['cast'])
        director = ''.join(latest_movie['director'])
        writer = ''.join(latest_movie['writer'])
        genre = '/'.join(latest_movie['genres'])

        def latest_information_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('بازگشت به جدید ترین فیلم ها ',callback_data='back_to_latest_movie'))
            return markup

        bot.edit_message_caption(f'نام فیلم : {latest_movie['name']}\nتوضیحات : {latest_movie['description']}\nژانر : {genre}\nمدت زمان فیلم : {latest_movie['runtime']}\nسال انتشار : {latest_movie['year']}\nبازیگران : {cast}\nکارگردان : {director}\nنویسنده : {writer}', cid, mid, reply_markup=latest_information_keyboard())

    elif data == 'watch_trailer_latest_movies':
        bot.answer_callback_query(call_id, 'تریلر فیلم')
        latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]

        movie_id = latest_movie['imdb_id']
        response_3 = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data_3 = response_3.json()
        meta_3 = data_3['meta']
        trailer_id = meta_3['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'

        def latest_trailer_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('مشاهده تریلر در یوتیوب', url=trailer_url))
            markup.add(InlineKeyboardButton('بازگشت به جدید ترین فیلم ها', callback_data='back_to_latest_movie'))
            return markup

        bot.edit_message_caption('تریلر فیلم', cid, mid, reply_markup=latest_trailer_keyboard())

    elif data == 'back_to_latest_movie':
            bot.answer_callback_query(call_id, 'جدید ترین فیلم ها')
            latest_movie = all_latest_movie_user[cid][number_of_latest_movie[cid]]
            genre = '/'.join(latest_movie['genres'])
            bot.edit_message_media(
                media=types.InputMediaPhoto(
                    media=latest_movie['poster'],
                    caption=f'نام فیلم :{latest_movie['name']}\nسال انتشار : {latest_movie['year']}\nژانر : {genre}'), chat_id=cid, message_id=mid, reply_markup=latest_movies_keyboard())
#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'فیلم بر اساس ژانر')
def movie_by_genre(message):
    cid = message.chat.id
    bot.send_message(cid, 'فیلم بر اساس ژانر :', reply_markup=movie_by_genre_keyboard())

def movie_by_genre_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('اکشن', callback_data='action_movies'),
               InlineKeyboardButton('علمی تخیلی', callback_data='science_fiction_movies'))
    markup.add(InlineKeyboardButton('درام', callback_data='darama_movies'))
    markup.add(InlineKeyboardButton('ماجراجویی', callback_data='adventure_movies'),
               InlineKeyboardButton('ترسناک', callback_data='scary_movies'))
    return markup

def back_movie_genres():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('بازگشت به ژانر ها', callback_data='back_to_movie_genre'))
    return markup

def movie_genre_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('صفحه بعدی', callback_data='next_movie_genre'),
                InlineKeyboardButton('صفحه قبلی', callback_data='prev_movie_genre'))
    markup.add(InlineKeyboardButton('افزودن به علاقه مندی ها', callback_data='favorite_movie_genre'))
    markup.add(InlineKeyboardButton('جزییات بیشتر', callback_data='more_details_movie_genre'),
                InlineKeyboardButton('مشاهده تریلر', callback_data='watch_trailer_movie_genre'))
    markup.add(InlineKeyboardButton('بازگشت به ژانر ها', callback_data='back_to_movie_genre'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['action_movies', 'science_fiction_movies', 'darama_movies', 'adventure_movies', 'scary_movies', 'back_to_movie_genre', 'next_movie_genre', 'prev_movie_genre', 'favorite_movie_genre', 'more_details_movie_genre', 'watch_trailer_movie_genre', 'back_movie_genres'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    if data == 'back_to_movie_genre':
        bot.answer_callback_query(call_id, 'فیلم بر اساس ژانر')
        bot.delete_message(cid, mid)
        bot.send_message(cid, 'فیلم بر اساس ژانر', reply_markup=movie_by_genre_keyboard())

    elif data == 'back_movie_genres':
        bot.answer_callback_query(call_id, 'بازگشت')
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        genre = '/'.join(latest_movie['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'action_movies':
        bot.answer_callback_query(call_id, 'فیلم های اکشن')
        response = requests.get(Base_URL + '/catalog/movie/top/genre=Action.json')
        data = response.json()
        all_movie_genre_user[cid] = data['metas']
        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'science_fiction_movies':
        bot.answer_callback_query(call_id, 'فیلم های علمی تخیلی')
        response = requests.get(Base_URL + '/catalog/movie/top/genre=Sci-Fi.json')
        data = response.json()
        all_movie_genre_user[cid] = data['metas']
        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'darama_movies':
        bot.answer_callback_query(call_id, 'فیلم های درام')
        response = requests.get(Base_URL + '/catalog/movie/top/genre=Drama.json')
        data = response.json()
        all_movie_genre_user[cid] = data['metas']
        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])
    
        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'adventure_movies':
        bot.answer_callback_query(call_id, 'فیلم های ماجراجویی')
        response = requests.get(Base_URL + '/catalog/movie/top/genre=Adventure.json')
        data = response.json()
        all_movie_genre_user[cid] = data['metas']
        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'scary_movies':
        bot.answer_callback_query(call_id, 'فیلم های ترسناک')
        response = requests.get(Base_URL + '/catalog/movie/top/genre=Horror.json')
        data = response.json()
        all_movie_genre_user[cid] = data['metas']
        number_of_movie_genre[cid] = 0
        movie_genre = all_movie_genre_user[cid][0]
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    if data == 'next_movie_genre':
            bot.answer_callback_query(call_id, 'صفحه بعد')
            number_of_movie_genre[cid] += 1
            movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
            genre = '/'.join(movie_genre['genres'])
    
            bot.edit_message_media(media=types.InputMediaPhoto(
                media=movie_genre['poster'],
                caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
            )

    elif data == 'prev_movie_genre':
        bot.answer_callback_query(call_id, 'صفحه قبل')
        number_of_movie_genre[cid] -= 1
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        genre = '/'.join(movie_genre['genres'])

        bot.edit_message_media(media=types.InputMediaPhoto(
            media=movie_genre['poster'],
            caption=f'نام فیلم :{movie_genre['name']}\nسال انتشار : {movie_genre['releaseInfo']}\nژانر : {genre}\n'), chat_id=cid, message_id=mid, reply_markup=movie_genre_keyboard()
        )

    elif data == 'favorite_movie_genre':
        bot.answer_callback_query(call_id, 'فیلم به فهرست علاقه مندی ها اضافه شد')
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]
        if cid not in f_movies:
            f_movies[cid] = []
        f_movies[cid].append(movie_genre['name'])
        
    elif data == 'more_details_movie_genre':
        bot.answer_callback_query(call_id, 'جزییات بیشتر')

        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]

        cast = '/'.join(movie_genre['cast'])
        director = ''.join(movie_genre['director'])
        writer = ''.join(movie_genre['writer'])
        genre = '/'.join(movie_genre['genres'])

        def back_genres():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('بازگشت',callback_data='back_movie_genres'))
            return markup

        bot.edit_message_caption(f'نام فیلم : {movie_genre['name']}\nتوضیحات : {movie_genre['description']}\nژانر : {genre}\nمدت زمان فیلم : {movie_genre['runtime']}\nسال انتشار : {movie_genre['year']}\nبازیگران : {cast}\nکارگردان : {director}\nنویسنده : {writer}', cid, mid, reply_markup=back_genres())
    elif data == 'watch_trailer_movie_genre':
        bot.answer_callback_query(call_id, 'تریلر فیلم')
        movie_genre = all_movie_genre_user[cid][number_of_movie_genre[cid]]

        movie_id = movie_genre['id']
        response = requests.get(Base_URL + f'/meta/movie/{movie_id}.json')
        data = response.json()
        meta = data['meta']
        trailer_id = meta['trailers'][0]['source']
        trailer_url = f'https://www.youtube.com/watch?v={trailer_id}'

        def trailer_movie_genre_keyboard():
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton('مشاهده تریلر در یوتیوب', url=trailer_url))
            markup.add(InlineKeyboardButton('بازگشت', callback_data='back_movie_genres'))
            return markup

        bot.edit_message_caption('تریلر فیلم', cid, mid, reply_markup=trailer_movie_genre_keyboard())



        
    



        # bot.edit_message_text('فیلم های اکشن', cid, mid, reply_markup=back_movie_genres())
    # elif data == 'science_fiction_movies':
    #     bot.answer_callback_query(call_id, 'ژانر علمی تخیلی')
    #     bot.edit_message_text('فیلم های علمی تخیلی', cid, mid, reply_markup=back_movie_genres())
    # elif data == 'darama_movies':
    #         bot.answer_callback_query(call_id, 'ژانر درام')
    #         bot.edit_message_text('فیلم های درام', cid, mid, reply_markup=back_movie_genres())
    # elif data == 'adventure_movies':
    #     bot.answer_callback_query(call_id, 'ژانر ماجراجویی')
    #     bot.edit_message_text('فیلم های ماجراجویی', cid, mid, reply_markup=back_movie_genres())
    # elif data == 'scary_movies':
    #     bot.answer_callback_query(call_id, 'ژانر ترسناک')
    #     bot.edit_message_text('فیلم های ترسناک', cid, mid, reply_markup=back_movie_genres())
#----------------------------------------------------------------------------------------------


@bot.message_handler(func=lambda message: message.text == 'جست و جوی فیلم')
def movie_search(message):
    cid = message.chat.id
    bot.send_message(cid, 'نام فیلم مورد نظر را جست و جو کنید :')
    user_steps[cid] = 'FN'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'FN')

# @bot.callback_query_handler(func=lambda call: call.data in [''])
# def callback_handler(call):
#     call_id = call.id
#     cid = call.message.chat.id
#     mid = call.message.message_id
#     data = call.data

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

@bot.message_handler(func=lambda message: message.text == 'فیلم های مورد علاقه')
def favorite_movies(message):
    cid = message.chat.id
    text = '\n• '.join(f_movies[cid])

    bot.send_message(cid, f'فیلم های مورد علاقه شما\n{'• ' + text}', reply_markup=delete_from_favorite_movies())

def delete_from_favorite_movies():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('حذف از علاقه مندی ها', callback_data='delete_from_favorite_movies'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['delete_from_favorite'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'delete_from_favorite':
        bot.answer_callback_query(call.id, 'حذف از علاقه مندی ها')
        bot.edit_message_text('سریال مورد نظر رو برای حذف کردن انتخاب کن', cid, mid, reply_markup=None)

#----------------------------------------------------------------------------------------------

@bot.message_handler(func=lambda message: message.text == 'سریال های مورد علاقه')
def favorite_series(message):
    cid = message.chat.id
    bot.send_message(cid, 'سریال های مورد علاقه :', reply_markup=delete_from_favorite_series())

def delete_from_favorite_series():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('حذف از علاقه مندی ها', callback_data='delete_from_favorite_series'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['delete_from_favorite_series'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'delete_from_favorite_series':
        bot.answer_callback_query(call.id, 'حذف از علاقه مندی ها')
        bot.edit_message_text('سریال مورد نظر رو برای حذف کردن انتخاب کن', cid, mid, reply_markup=None)

#==============================================================================================
#زیر منوی حساب کاربری

user_data = dict()

@bot.message_handler(func=lambda message: message.text in ['ثبت نام'])
def user_name_handler(message):
    cid = message.chat.id
    user_data[cid] = dict()
    bot.send_message(cid, 'نام کامل خود را وارد کنید')
    user_steps[cid] = 'UN'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'UN')
def phone_number_handler(message):
    user_steps.pop(cid)
    cid = message.chat.id
    user_data[cid]['name'] = message.text
    bot.send_message(cid, 'شماره تلفن خود را وارد کنید')
    user_steps[cid] = 'PN'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'PN')
def email_handler(message):
    user_steps.pop(cid)
    cid = message.chat.id
    user_data[cid]['phone_number'] = message.text
    bot.send_message(cid, 'ایمیل خود را وارد کنید')
    user_steps[cid] = 'EM'

@bot.message_handler(func=lambda message: user_steps.get(message.chat.id) == 'EM')
def confirm_loggin(message):
    user_steps.pop(cid)
    cid = message.chat.id
    user_data[cid]['email'] = message.text
    bot.send_message(cid, 'ثبت نام شما تکمیل شد')


@bot.message_handler(func=lambda message: message.text in ['اطلاعات حساب'])
def user_info_handler(message):
    cid = message.chat.id
    bot.send_message(cid, f'نام شما : {user_data[cid]['name']}\nشماره تلفن شما : {user_data[cid]['phone_number']}\nایمیل شما : {user_data[cid]['email']}')

@bot.message_handler(func=lambda message: message.text in ['ویرایش اطلاعات'])
def edit_handler(message):
    cid = message.chat.id
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('تغییر شماره تلفن', 'تغییر نام')
    keyboard.add('تغییر ایمیل')
    keyboard.add('بازگشت به حساب کاربری', 'بازگشت به منوی اصلی')
    bot.send_message(cid,  'اطلاعات خود را ویرایش کنید : ', reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text in ['تغییر نام', 'تغییر شماره تلفن', 'تغییر ایمیل'])
def edit_info_handler(mesaage):
    cid = mesaage.chat.id
    text = mesaage.text
    if text == 'تغییر نام':
        bot.send_message(cid, 'نام جدید خود را وارد کنید')
        user_steps[cid] = 'NN'
    @bot.message_handler(func=lambda message: user_steps.get(mesaage.chat.id) == 'NN')
    def new_name(mesaage):
        cid = mesaage.chat.id
        bot.send_message(cid, 'نام جدید ثبت شد')
        user_data[cid]['name'] = mesaage.text
        

    if text == 'تغییر شماره تلفن':
        bot.send_message(cid, 'شماره تلفن جدید خود را وارد کنید')
        user_steps[cid] = 'NPH'
    @bot.message_handler(func=lambda message: user_steps.get(mesaage.chat.id) == 'NPH')
    def new_phone_number(mesaage):
        cid = mesaage.chat.id
        user_data[cid]['phone_number'] = mesaage.text
        bot.send_message(cid, 'شماره تلفن جدید ثبت شد')


    if text == 'تغییر ایمیل': 
        bot.send_message(cid, 'ایمیل جدید خود را وارد کنید')
        user_steps[cid] = 'NE'
    @bot.message_handler(func=lambda message: user_steps.get(mesaage.chat.id) == 'NE')
    def new_email_number(mesaage):
        cid = mesaage.chat.id
        user_data[cid]['email'] = mesaage.text
        bot.send_message(cid, 'ایمیل جدید ثبت شد')
#==============================================================================================
#زیر منوی اشتراک

@bot.message_handler(func=lambda message: message.text == 'پلن های اشتراک')
def subscription(message):
    cid = message.chat.id
    bot.send_message(cid, 'پلن های اشتراکمون :', reply_markup=subscription_keyboard())

def subscription_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('یک ماهه', callback_data='sub_one_month'),
               InlineKeyboardButton('سه ماهه', callback_data='sub_three_month'))
    markup.add(InlineKeyboardButton('شش ماهه', callback_data='sub_six_month'))
    return markup

def one_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('تایید خرید', callback_data='confirm_purchase_one_subscription'))
    markup.add(InlineKeyboardButton('بازگشت', callback_data='back_sub'))
    return markup

def three_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('تایید خرید', callback_data='confirm_purchase_three_subscription'))
    markup.add(InlineKeyboardButton('بازگشت', callback_data='back_sub'))
    return markup

def six_subscription_price_keyboard():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('تایید خرید', callback_data='confirm_purchase_six_subscription'))
    markup.add(InlineKeyboardButton('بازگشت', callback_data='back_sub'))
    return markup

@bot.callback_query_handler(func=lambda call: call.data in ['sub_one_month', 'sub_three_month', 'sub_six_month', 'confirm_purchase_one_subscription', 'confirm_purchase_three_subscription', 'confirm_purchase_six_subscription', 'back_sub'])
def callback_handler(call):
    call_id = call.id
    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data
    if data == 'back_sub':
        bot.answer_callback_query(call_id, 'منوی اشتراک')
        bot.edit_message_text('پلن های اشتراکمون', cid, mid, reply_markup=subscription_keyboard())
    elif data == 'sub_one_month':
        bot.answer_callback_query(call.id, 'اشتراک یک ماهه')
        bot.edit_message_text('قیمت اشتراک یک ماهه : 130 هزار تومان', cid, mid, reply_markup=one_subscription_price_keyboard())
    elif data == 'sub_three_month':
        bot.answer_callback_query(call.id, 'اشتراک سه ماهه')
        bot.edit_message_text('قیمت اشتراک سه ماهه : 340 هزار تومان', cid, mid, reply_markup=three_subscription_price_keyboard())
    elif data == 'sub_six_month':
        bot.answer_callback_query(call.id, 'اشتراک شش ماهه')
        bot.edit_message_text('قیمت اشتراک شش ماهه : 700 هزار تومان', cid, mid, reply_markup=six_subscription_price_keyboard())
    elif data == 'confirm_purchase_one_subscription':
         bot.answer_callback_query(call.id, 'خرید اشتراک شش ماهه')
         bot.edit_message_text('پرداخت', cid, mid, reply_markup=one_subscription_price_keyboard())
    elif data == 'confirm_purchase_three_subscription':
        bot.answer_callback_query(call.id, 'خرید اشتراک سه ماهه')
        bot.edit_message_text('پرداخت', cid, mid, reply_markup=three_subscription_price_keyboard())
    elif data == 'confirm_purchase_six_subscription':
         bot.answer_callback_query(call.id, 'خرید اشتراک شش ماهه')
         bot.edit_message_text('پرداخت', cid, mid, reply_markup=six_subscription_price_keyboard())

#----------------------------------------------------------------------------------------------
# زیر منوی وضعیت اشتراک

@bot.message_handler(func=lambda message: message.text == 'وضعیت اشتراک')
def subscription_status(message):
    cid = message.chat.id
    bot.send_message(cid, 'اشتراک تهیه شده :\nمدت زمان باقی مانده :')
#==============================================================================================


bot.infinity_polling()