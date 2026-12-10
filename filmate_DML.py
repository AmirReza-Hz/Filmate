import mysql.connector
from Config import *

#حساب کاربری 
#======================================================================================================================
def Save_User_Data(user_id, name, phone_number, email):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO user VALUES(%s, %s, %s, %s)""", 
                    (user_id, name, phone_number, email))
    connection.commit()
    cursor.close()
    connection.close()
    print("User data imported successfully")

def Update_User_Name(new_name, cid):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute(f"""UPDATE user SET name = %s WHERE user_id = %s""", (new_name, cid))
    connection.commit()
    cursor.close()
    connection.close()
    print("User name updated successfully")

def Update_User_Phone_Number(new_phone_number, cid):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""UPDATE user SET phone_number = %s WHERE user_id = %s""", (new_phone_number, cid))
    connection.commit()
    cursor.close()
    connection.close()
    print("User Phone number updated successfully")

def Update_User_Email(new_email, cid):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""UPDATE user SET email = %s WHERE user_id = %s""", (new_email, cid))
    connection.commit()
    cursor.close()
    connection.close()
    print("User emial updated successfully")

#ژانر
#======================================================================================================================
def Save_Genre_Data(genre_id, name):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO genre 
                    VALUES(%s, %s)""",(genre_id, name))
    connection.commit()
    cursor.close()
    connection.close()
    print("Genre data imported successfully")

#فیلم ها
#======================================================================================================================
def Save_Movie_Data(name, rating):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO movie(name, rating) 
                    VALUES(%s, %s)""",(name, rating))
    connection.commit()
    movie_id = cursor.lastrowid
    cursor.close()
    connection.close()
    print("Movie data imported successfully")
    return movie_id

#مووی ژانر
#======================================================================================================================
def Save_Movie_Genre_Data(movie_id, genre_id):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO movie_genre(movie_id, genre_id) 
                    VALUES(%s, %s)""",(movie_id, genre_id))
    connection.commit()
    cursor.close()
    connection.close()
    print("Movie_Genre data imported successfully")

#علاقه مندی ها
#======================================================================================================================
def Save_Favorite_Data(user_id, movie_id):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""INSERT INTO favorite(user_id, movie_id) 
                    VALUES(%s, %s)""",(user_id, movie_id))
    connection.commit()
    cursor.close()  
    connection.close()
    print("Favorite data imported successfully")

def Delete_Favorite_Data(user_id, movie_id):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""DELETE FROM favorite WHERE user_id = %s AND movie_id = %s""",(user_id, movie_id))
    connection.commit()
    cursor.close()
    connection.close()
    print("Delete Favorite data imported successfully")

#اشتراک
#======================================================================================================================
def Save_Subscription_Data(user_id, start_date, end_date, status, plan_type):
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()

    cursor.execute("""INSERT INTO subscription (user_id, start_date, end_date, status, plan_type)
                    VALUES (%s, %s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE
                    start_date = VALUES(start_date),
                    end_date = VALUES(end_date),
                    status = VALUES(status),
                    plan_type = VALUES(plan_type)""", 
                    (user_id, start_date, end_date, status, plan_type))
    connection.commit()
    cursor.close()
    connection.close()
    print("Subscription data imported successfully")