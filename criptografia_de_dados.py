from Crypto.Cipher import AES
from db import cursor,conexao
from dotenv import load_dotenv
import os

load_dotenv()

chave = os.getenv("CHAVE")

def criptografar(no_cript):
    # # DEFINIÇÃO DA CIFRA E DO MODO DA CRIPTOGRAFIA SIMÉTRICA AES
    cipher = AES.new(chave,AES.MODE_EAX)
    # CRIPTOGRAFAR DADO
    cript,tag = cipher.encrypt_and_digest(no_cript.encode('utf-8'))
    
    return cript + tag + cipher.nonce


# CHAVE SECRETA
chave = b'^zv5QgBwLwV3EXHd'

usuario = {
    'documento':None,
    'cartao': None,
    'valor':None
}

# LOOP PARA PREENCHER OS CAMPOS DO DICIONARIO USUARIO
for i,j in enumerate(usuario.keys()):
    dado = input(f"Digite o valor de {j}: ")    
    if j != 'valor':        
        usuario[j] = criptografar(dado).hex() #NECESSÁRIO COLOCAR EM HEXADECIMAL
    else:
        usuario[j] = dado

# INSERE OS DADOS NO BANCO
try:
    cursor.execute(f"""INSERT INTO USER_DATA (userDocument,creditCardToken,value) 
                       VALUES('{usuario['documento']}',
                              '{usuario['cartao']}',
                               {usuario['valor']})""")
    
    conexao.commit()
    print("inserido com sucess")
except Exception as erro:
    print("erro: ", erro)   













# print(cartao_cript.hex())

# #DESCRIPTOGRAFAR
# cipher = AES.new(chave,AES.MODE_EAX,nonce=nonce)
# decript = cipher.decrypt_and_verify(cartao_cript,tag)

# print(decript)