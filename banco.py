import mysql.connector
from dotenv import load_dotenv
import os
import bcrypt

load_dotenv()

def conectar():
    conexao = mysql.connector.connect(
        use_pure=True,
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


def verificacao_campos(usuario, senha):
    if usuario.isalpha() and len(senha) > 6:
            print("Sucesso nos campos!")
            return True
    else:
        return False




def salvar_usuario(usuario, senha):
    campos_verificados = verificacao_campos(usuario, senha)

    if not campos_verificados:
        return False
    
    senha_hash = transformar_hash(senha)
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        comando = "INSERT INTO usuarios_criados (usuario, senha) VALUES (%s,%s)"

        cursor.execute(comando, (usuario, senha_hash))
        conexao.commit()
        return True

    except mysql.connector.IntegrityError as e:
        return False
    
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
        comando = "SELECT senha FROM usuarios_criados WHERE usuario = %s "         #verifica se o usuario é true ou nao
        cursor.execute(comando, (usuario_digitado,))
        linha = cursor.fetchone()

        if linha is None:
            return False

        senha_hash = linha[0]
        verificacao = verificar_senha(senha_hash, senha_digitada)       #verifica a senha transformada se é true ou nao
        return verificacao
        

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
   a = salvar_usuario("Perro", "Pepe143")
   print(a)
   

    