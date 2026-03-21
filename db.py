import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv('HOST')
USER = os.getenv('USER')
PASSWORD = os.getenv('PASSWORD')
DATABASE = os.getenv('DATABASE')

try:
    conexao = mysql.connector.connect(host=HOST,password=PASSWORD,user=USER,database=DATABASE)
    cursor = conexao.cursor()
    print("Conectado")
except:
    print()