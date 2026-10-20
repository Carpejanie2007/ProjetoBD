import mysql.connector
from dotenv import load_dotenv
import os
import bcrypt

load_dotenv()

def conectar():
    conexao = mysql.connector.connect(
    host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_DATABASE'),
    )

    return conexao

def transformar_hash(senha):
    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt(12))
    senha_hash = senha_hash.decode()                           #Transforma a senha em hash
    return senha_hash

def salvar_usuario(usuario, senha):
    senha_hash = transformar_hash(senha)
    conexao = conectar()
    cursor = conexao.cursor()


    try:
        comando = "INSERT INTO usuarios_criados (usuario, senha) VALUES (%s,%s)"

        cursor.execute(comando, (usuario, senha_hash))
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

# def consultar_usuario(usuario, senha):
#     conexao = conectar()
#     cursor = conexao.cursor()
#     try:
#         comando = "SELECT * FROM usuarios_criados WHERE usuario = %s AND senha = %s"

#         cursor.execute(comando, (usuario, senha))
#         conexao.commit()
#     finally:
#         print("Esse usuario ja existe!")
#         cursor.close()
#         conexao.close()





if __name__ == "__main__":
    salvar_usuario("Pedro", "Pepe123")