import os
from dotenv import load_dotenv
load_dotenv()

database_user = os.environ.get('DB_USER')
database_password = os.environ.get('DB_PASSWORD')
database_host = os.environ.get('DB_HOST')
database_name = os.environ.get('DB_NAME')
bot_token = os.environ.get('BOT_TOKEN')

db_config = {'user' : database_user, 'password' : database_password, 'host' : database_host, 'database' : database_name, 'token' : bot_token}