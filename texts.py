
PAYMENT_TEXTS = {
    'enter_card_number': '💳 شماره کارت خود را وارد کنید',
    'invalid_card_number': '❌ شماره کارت معتبر نیست',
    'enter_cvv2': '🔐 cvv2 خود را وارد کنید',
    'invalid_cvv2': '❌ cvv2 معتبر نیست',
    'enter_expiration_date': '📅 تاریخ انقضا کارت را وارد کنید (XX/YY)',
    'invalid_expiration_date': '❌ تاریخ انقضا معتبر نیست',
    'dynamic_password': '🔑 رمز پویا',
    'enter_dynamic_password': '📩 رمز پویا ارسال شده را وارد کنید',
    'payment_successful': '✅ پرداخت موفقیت آمیز بود',
    'invalid_dynamic_password': '❌ رمز پویا معتبر نیست',
}


MAIN_MENU_TEXTS = {
    'movies': '🎬 فیلم ها',
    'series': '📺 سریال ها',
    'favorites': '❤️ علاقه مندی ها',
    'account': '👤 حساب کاربری',
    'subscription': '💎 اشتراک',
    'welcome': '👋 به ربات فیلم و سریال خوش اومدی \n از بین گزینه های زیر یکی رو انتخاب کن',
}


NAVIGATION_TEXTS = {
    # Movie menu
    'newest_movies': '🆕 جدید ترین فیلم ها',
    'popular_movies': '🔥 فیلم های محبوب',
    'movies_by_genre': '🎭 فیلم بر اساس ژانر',
    'movie_search': '🔎 جست و جوی فیلم',
    'movies_menu_title': '🎬 منوی فیلم ها : ',


    # Series menu
    # 'newest_series': 'جدید ترین سریال ها ',
    # 'popular_series': 'سریال های محبوب',
    # 'series_by_genre': 'سریال بر اساس ژانر',
    # 'series_search': 'جست و جوی سریال',
    # 'series_menu_title': 'منوی سریال ها : ',
    'series_coming_soon': 'بخش سریال‌ها به‌زودی راه‌اندازی خواهد شد.',

    # Favorites menu
    # 'favorite_series': 'سریال های مورد علاقه ',
    'favorite_movies': '❤️ فیلم های مورد علاقه',
    'favorites_menu_title': '📂 منوی علاقه مندی ها : ',
    'remove_from_favorites': '🗑️ حذف از علاقه مندی ها',

    # Account menu
    'account_info': '📋 اطلاعات حساب',
    'register': '📝 ثبت نام',
    'edit_account': '✏️ ویرایش اطلاعات',
    'account_menu_title': '👤 منوی حساب کاربری : ',

    # Subscription menu
    'subscription_status': '📊 وضعیت اشتراک',
    'subscription_plans': '💎 پلن های اشتراک',
    'buy_subscription': '🛒 خرید اشتراک',
    'subscription_menu_title': '💳 منوی اشتراک : ',

    # Navigation buttons
   'back_to_main': '🏠 بازگشت به منوی اصلی',
    'back_to_movies': '🎬 بازگشت به فیلم ها',
    'back_to_series': '📺 بازگشت به سریال ها',
    'back_to_favorites': '❤️ بازگشت به علاقه مندی ها',
    'back_to_account': '👤 بازگشت به حساب کاربری',
    'back_to_subscription': '💎 بازگشت به اشتراک',

    # Main menu
    'main_menu_title': '🏠 منوی اصلی : ',
}


MOVIE_TEXTS = {
    # Movie information
    'movie_name': '🎬 نام فیلم :',
    'release_year': '📅 سال انتشار :',
    'genre': '🎭 ژانر :',
    'rating': '⭐ امتیاز :',

    # Popular movies buttons
    'next_page': '➡️ صفحه بعد',
    'previous_page': '⬅️ صفحه قبل',
    'add_to_favorites': '❤️ افزودن به علاقه مندی ها',
    'more_details': '📖 جزییات بیشتر',
    'watch_trailer': '▶️ مشاهده تریلر',

    # Callback messages
    'movie_added_to_favorites': '❤️ فیلم به فهرست علاقه مندی ها اضافه شد',
    'movie_added_to_favorites_last': '⚠️ این فیلم قبلاً به علاقه‌مندی‌ها اضافه شده',

    # Popular Movies - Trailer & Details
    'trailer_callback': '🎬 تریلر فیلم',
    'watch_trailer_youtube': '▶️ مشاهده تریلر در یوتیوب',
    'back_to_popular_movies': '⬅️ بازگشت به فیلم های محبوب',
    'details_callback': '📖 جزییات بیشتر فیلم',
    'description': '📝 توضیحات :',
    'runtime': '⏱️ مدت زمان فیلم :',
    'country': '🌍 کشور سازنده :',
    'cast': '🎭 بازیگران :',
    'director': '🎬 کارگردان :',
    'writer': '✍️ نویسنده :',
    'movie_not_found_in_database': 'فیلم در دیتابیس پیدا نشد.',

    # Latest Movies
    'back_to_latest_movies': '⬅️ بازگشت به جدید ترین فیلم ها',
    'latest_movies_callback': '🆕 جدید ترین فیلم ها',
}

# Movie By Genre

MOVIE_GENRE_TEXTS = {
    # Genre Menu
    'genre_menu_prompt': '🎭 فیلم بر اساس ژانر',
    'back_button': '🔙 بازگشت',
    'back_to_genres': '⬅️ بازگشت به ژانر ها',

    # Genre Buttons
   'action': '💥 اکشن',
    'science_fiction': '🚀 علمی تخیلی',
    'drama': '🎭 درام',
    'adventure': '🗺️ ماجراجویی',
    'horror': '👻 ترسناک',

    # Genre Callback Messages
    'action_movies': '💥 فیلم های اکشن',
    'science_fiction_movies': '🚀 فیلم های علمی تخیلی',
    'drama_movies': '🎭 فیلم های درام',
    'adventure_movies': '🗺️ فیلم های ماجراجویی',
    'horror_movies': '👻 فیلم های ترسناک',

    'genre_selected': 'در حال دریافت فیلم‌های ژانر'
}

# Movie Search

MOVIE_SEARCH_TEXTS = {
    # Search
    'search_prompt': '🔎 نام فیلم مورد نظر را جست و جو کنید :',
    'movie_not_found': '❌ فیلم مورد نظر یافت نشد',

    # Back Button
    'back_to_movie_search': '⬅️ بازگشت به ژانرها',
}

# Favorites

FAVORITES_TEXTS = {
    # Favorite Movies
    'favorite_movies_title': '❤️ فیلم های مورد علاقه شما',
    'delete_instruction': '🗑️ برای حذف فیلم از علاقه مندی ها روی نام آن کلیک کنید',
    'empty_favorites': '📭 لیست علاقه‌مندی‌های شما خالی است',
    'movie_removed_from_favorites': '✅ فیلم از علاقه مندی ها حذف شد ',
}


ACCOUNT_TEXTS = {
    # Registration
    'enter_full_name': '👤 نام کامل خود را وارد کنید',
    'already_registered': '⚠️ شما قبلا ثبت نام کرده اید',
    'name_cannot_contain_numbers': '❌ نام نمی تواند شامل اعداد باشد',
    'enter_phone_number': '📱 شماره تلفن خود را وارد کنید',
    'invalid_phone_number': '❌ لطفا شماره تلفن خود را به درستی وارد کنید',
    'enter_email': '📧 ایمیل خود را وارد کنید',
    'invalid_email': '❌ لطفا ایمیل خود را به درستی وارد کنید',
    'registration_completed': '✅ ثبت نام شما تکمیل شد',

    # Account Information
    'your_name': '👤 نام شما :',
    'your_phone_number': '📱 شماره تلفن شما :',
    'your_email': '📧 ایمیل شما :',

    # Edit Account
    'change_phone_number': '📱 تغییر شماره تلفن',
    'change_name': '👤 تغییر نام',
    'change_email': '📧 تغییر ایمیل',
    'edit_information_prompt': '✏️ اطلاعات خود را ویرایش کنید :',
    'not_registered': '⚠️ شما هنوز ثبت نام نکرده اید',

    # Update Information
    'enter_new_name': '👤 نام جدید خود را وارد کنید',
    'new_name_registered': '✅ نام جدید ثبت شد',
    'enter_new_phone_number': '📱 شماره تلفن جدید خود را وارد کنید',
    'new_phone_registered': '✅ شماره تلفن جدید ثبت شد',
    'enter_new_email': '📧 ایمیل جدید خود را وارد کنید',
    'new_email_registered': '✅ ایمیل جدید ثبت شد',
}

# Subscription Plans

SUBSCRIPTION_TEXTS = {
    # Subscription Menu
   'plans_prompt': '💎 پلن های اشتراکمون :',
    'plans_callback': '💎 پلن های اشتراکمون',
    'not_registered': '⚠️ ابتدا باید در ربات ثبت نام کنید',
    'subscription_menu_callback': '💳 منوی اشتراک',

    # Subscription Plans Buttons
    'one_month': '📅 یک ماهه',
    'three_months': '📅 سه ماهه',
    'six_months': '📅 شش ماهه',

    # Subscription Prices
    'one_month_price': '💰 قیمت اشتراک یک ماهه : 130 هزار تومان',
    'three_months_price': '💰 قیمت اشتراک سه ماهه : 340 هزار تومان',
    'six_months_price': '💰 قیمت اشتراک شش ماهه : 700 هزار تومان',

    # Purchase Buttons
    'confirm_purchase': '✅ تایید خرید',
    'back_button': '🔙 بازگشت',

    # Subscription Callback Messages
    'one_month_callback': '📅 اشتراک یک ماهه',
    'three_months_callback': '📅 اشتراک سه ماهه',
    'six_months_callback': '📅 اشتراک شش ماهه',

    # Purchase Callback Messages
    'buy_one_month': '🛒 خرید اشتراک یک ماهه',
    'buy_three_months': '🛒 خرید اشتراک سه ماهه',
    'buy_six_months': '🛒 خرید اشتراک شش ماهه',

    # Subscription Status

    'your_subscription_status': '📊 وضعیت اشتراک شما',
    'active_status': '✅ فعال',
    'expired_status': '⌛ منقضی ‌شده',
    'no_active_subscription': '⚠️ شما اشتراک فعالی ندارید',
    'subscription_ended': '❌ اشتراک شما به پایان رسیده است',
    'no_subscription_message': '⚠️ شما اشتراکی ندارید \n ابتدا اشتراک تهیه نمایید',

    # Subscription Details

    'status_label': '📊 وضعیت:',
    'plan_label': '💎 نوع اشتراک:',
    'start_date_label': '📅 تاریخ شروع:',
    'end_date_label': '📅 تاریخ پایان:',
    'remaining_time_label': '⏳ زمان باقی‌مانده:',

    # Plan Names
    'one_month_plan': '📅 یک‌ ماهه',
    'three_months_plan': '📅 سه‌ ماهه',
    'six_months_plan': '📅 شش‌ ماهه',
    'already_have_active_subscription': 'شما در حال حاضر اشتراک فعال دارید.',
    'active_status': 'فعال',
    'remaining_days': '{} روز',
}