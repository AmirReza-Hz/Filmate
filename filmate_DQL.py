import mysql.connector
from Config import *

def Read_User_Data(cid):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM user WHERE user_id = %s""", (cid,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user

def Read_Genre_Data():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM genre""")
    genres = cursor.fetchall()
    cursor.close()
    connection.close()
    return genres

def Read_Movie_Data():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT * FROM movie""")
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return result

def Read_Genre_ID_By_Name(name):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT genre_id FROM genre WHERE name = %s""", (name,))
    result = cursor.fetchone()
    cursor.close()
    connection.close()

    if result:
        return result[0]

    return None


def Read_Movie_ID_By_Name(name):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT movie_id FROM movie WHERE name = %s LIMIT 1""", (name,))
    result = cursor.fetchone()
    cursor.close()
    connection.close()

    if result:
        return result[0]

    return None

def Read_Favorite_Data_By_User_ID(user_id):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()

    cursor.execute("""SELECT movie.movie_id, movie.name FROM favorite JOIN movie ON favorite.movie_id = movie.movie_id WHERE favorite.user_id = %s""", (user_id,))
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return result

def Read_Subscription_Data_By_User_ID(user_id):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""SELECT start_date, end_date, status, plan_type FROM subscription WHERE user_id = %s""", (user_id,))
    result = cursor.fetchone()
    cursor.close()
    connection.close()
    return result