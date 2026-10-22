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
    senha = senha_hash.decode()                           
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

def verificar_senha(senha_hash,senha_digitada):

    senha_bytes = senha_digitada.encode('utf-8')
    hash_bytes = senha_hash.encode('utf-8')

    return bcrypt.checkpw(senha_bytes, hash_bytes)


def verificar_login(usuario_digitado, senha_digitada):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        comando = "SELECT senha FROM usuarios_criados WHERE usuario = %s "
        cursor.execute(comando, (usuario_digitado,))
        linha = cursor.fetchone()

        if linha is None:
            return False

        senha_hash = linha[0]
        verificacao = verificar_senha(senha_hash, senha_digitada)
        return verificacao
        

    finally:
        cursor.close()
        conexao.close()



# def logar_usuario(verificar_usuario, verificar_senha):
#     if verificar_usuario and verificar_senha == True:
#         return "Entrando..."
#     return "Usuário ou senha errado!"


    


if __name__ == "__main__":
   a=verificar_login("Pedro", "Pepe13")
   print(a)
   

    