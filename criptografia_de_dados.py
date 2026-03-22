from Crypto.Cipher import AES
import hashlib
from db import cursor,conexao
from dotenv import load_dotenv
import os

load_dotenv()

chave = os.getenv("CHAVE_SECRETA")

def criptografar(no_cript):
    # # DEFINIÇÃO DA CIFRA E DO MODO DA CRIPTOGRAFIA SIMÉTRICA AES
    cipher = AES.new(chave,AES.MODE_EAX)
    # CRIPTOGRAFAR DADO
    cript,tag = cipher.encrypt_and_digest(no_cript.encode('utf-8'))
    print(cipher.nonce)
    print(tag)
    print(cript)
    
    return  cipher.nonce + tag + cript 


# CHAVE SECRETA
chave = b'^zv5QgBwLwV3EXHd'

usuario = {
    'documento':None,
    'cartao': None,
    'valor':None,
    'usuario':None,
    'senha':None
}

# LOOP PARA PREENCHER OS CAMPOS DO DICIONARIO USUARIO
for i,j in enumerate(usuario.keys()):
    dado = input(f"Digite o valor de {j}: ")    
    if j == 'documento' or j == 'cartao':        
        usuario[j] = criptografar(dado).hex() #NECESSÁRIO COLOCAR EM HEXADECIMAL
    elif j == 'senha':
        usuario[j] = hashlib.sha256(dado.encode()).hexdigest()
    else:
        usuario[j] = dado

# INSERE OS DADOS NO BANCO
try:

    query = """
            INSERT INTO USER_DATA 
            (userDocument, creditCardToken, value, usuario, senha)
            VALUES (%s, %s, %s, %s, %s)
            """
    dados = (usuario['documento'],usuario['cartao'],usuario['valor'],usuario['usuario'],usuario['senha'])
    print(usuario)

    cursor.execute(query, dados)
    
    conexao.commit()
    print("inserido com sucesso")
except Exception as erro:
    print("erro: ", erro)   