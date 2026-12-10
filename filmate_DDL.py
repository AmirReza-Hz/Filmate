import mysql.connector
from Config import *


def Create_filmate_DataBase(database_name):
    connection = mysql.connector.connect(user=database_user, password=database_password, host=database_host)
    cursor = connection.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name};")
    cursor.close()
    connection.close()
    print("DataBase created successfully")


def Create_User_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS user (
                            user_id             BIGINT UNSIGNED NOT NULL,
                            name                VARCHAR(100) NOT NULL,
                            phone_number        VARCHAR(20) NOT NULL,
                            email               VARCHAR(150) NOT NULL,
                            PRIMARY KEY         (user_id),
                            UNIQUE              (phone_number),
                            UNIQUE              (email)
                            );
                    """)
    cursor.close()
    connection.close()


def Create_Genre_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS genre (
                            genre_id            INT UNSIGNED NOT NULL,
                            name                VARCHAR(50) NOT NULL,
                            PRIMARY KEY         (genre_id),
                            UNIQUE              (name)
                            );  
                    """)
    cursor.close()
    connection.close()

def Create_Movie_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS movie (
                            movie_id            INT UNSIGNED NOT NULL,
                            name                VARCHAR(200) NOT NULL,
                            rating              DECIMAL(3,1) NOT NULL,
                            PRIMARY KEY         (movie_id)
                            );
                    """)
    cursor.close()
    connection.close()


def Create_Movie_Genre_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS movie_genre (
                            movie_genre_id      INT UNSIGNED NOT NULL AUTO_INCREMENT,
                            movie_id INT        UNSIGNED NOT NULL,
                            genre_id INT        UNSIGNED NOT NULL,
                            PRIMARY KEY         (movie_genre_id),
                            UNIQUE KEY          (movie_id, genre_id),
                            FOREIGN KEY         (movie_id) REFERENCES movie(movie_id),
                            FOREIGN KEY         (genre_id) REFERENCES genre(genre_id)
                            );
                    """)
    cursor.close()
    connection.close()

def Create_Favorite_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS favorite (
                            favorite_id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
                            user_id             BIGINT UNSIGNED NOT NULL,
                            movie_id            INT UNSIGNED NOT NULL,

                            PRIMARY KEY         (favorite_id),
                            UNIQUE KEY          (user_id, movie_id),

                            FOREIGN KEY         (user_id) REFERENCES user(user_id),
                            FOREIGN KEY         (movie_id) REFERENCES movie(movie_id)
                            );
                    """)
    cursor.close()
    connection.close()

def Create_Subscription_Table():
    connection = mysql.connector.connect(user=db_config['user'], password=db_config['password'], host=db_config['host'], database=db_config['database'])
    cursor = connection.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS subscription (
                            subscription_id     INT UNSIGNED NOT NULL,
                            user_id             BIGINT UNSIGNED NOT NULL,
                            start_date          DATETIME NOT NULL,
                            end_date            DATETIME NOT NULL,
                            status              VARCHAR(20) NOT NULL,
                            plan_type           VARCHAR(20) NOT NULL,
                            PRIMARY KEY         (subscription_id),
                            UNIQUE KEY          (user_id),
                            FOREIGN KEY (user_id) REFERENCES user(user_id)
                            );
                    """)
    cursor.close()
    connection.close()