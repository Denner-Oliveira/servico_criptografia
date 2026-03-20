import mysql.connector
from mysql.connector import errorcode
from dotenv import load_dotenv
import os

load_dotenv()

HOST =os.getenv("HOST")
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
DATABASE = os.getenv("DATABASE")

try:
    # conexao = mysql.connector.connect(host="localhost",user="root",password="uni,312",database="desafio")
    conexao = mysql.connector.connect(host=HOST,user=USER,password=PASSWORD,database=DATABASE)
    cursor = conexao.cursor()
    print("Conexão realizada com sucesso")
except mysql.connector.Error as error:
    if error.errno == errorcode.ER_BAD_DB_ERROR:
        print("Nome do banco não encontrado")
    elif error.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Nome ou usuário inválido")
    else:
        print(error)