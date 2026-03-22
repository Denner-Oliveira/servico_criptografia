from Crypto.Cipher import AES
from db import cursor, conexao
from dotenv import load_dotenv
import os
import hashlib

load_dotenv()

# CHAVE = os.getenv("CHAVE_SECRETA")
CHAVE = b'^zv5QgBwLwV3EXHd'

print(CHAVE)

def descriptografar(dado):
    # # DEFINIÇÃO DA CIFRA E DO MODO DA CRIPTOGRAFIA SIMÉTRICA AES
    cipher = AES.new(CHAVE,AES.MODE_EAX,nonce=dado[:16])
    # CRIPTOGRAFAR DADO
    decript = cipher.decrypt_and_verify(dado[32:],dado[16:32])
    
    return decript

def consultar():
    usuario = input("Digite o seu usuario: ")
    senha = hashlib.sha256(input("Digite a sua senha: ").encode()).hexdigest()

    dados = (usuario,senha) 
    
    query = """
            SELECT u.userDocument, u.creditCardToken
            FROM USER_DATA U
            WHERE U.usuario = %s
            AND   U.SENHA = %s"""
    
    cursor.execute(query,dados)

    result = cursor.fetchone()

    cartao = bytes.fromhex(result[0])
    documento = bytes.fromhex(result[1])
    
    print('Cartão: '+ descriptografar(cartao).decode('utf-8'))
    print('Documento: ' + descriptografar(documento).decode('utf-8'))

consultar()
