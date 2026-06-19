import os
import requests as request
from dotenv import load_dotenv
from supabase import create_client, Client

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
zapi_instance: str = os.environ.get("ZAPI_INSTANCE")
zapi_token: str = os.environ.get("ZAPI_TOKEN")

if not all([url, key, zapi_instance, zapi_token]):
    print("Erro: Faltam variaveis de ambiente. Verifique o arquivo .env")
    exit()
    
# Inicializa o Supabase
supabase: Client = create_client(url, key)
print("Inicializando")

try:
    # Busca os contatos
    response = supabase.table('contatos').select('*').execute()   
    contatos = response.data
    
    if not contatos:
        print("Nenhum contato encontrado")
        exit()
        
    for contato in contatos:
        nome = contato.get('nome')
        telefone = contato.get('telefone')
        
        # Formata a mensagem para o contato
        mensagem = f"Olá, {nome} tudo bem com você?"
        
        # Endpoint da API do ZAPI
        endpoint_zapi = f"https://api.z-api.io/instances/3F4E309BD02EC2031743F2E2CB1ECD25/token/A0996E8D3ED487D8191F5B99/send-text"
        
        # O pacote de dados para enviar
        payload = {
            "phone": telefone,
            "message": mensagem
        }
        
        print(f"Enviando mensagem para {nome} ({telefone})")
        
        # Dispara a resquisição
        resposta_zapi = request.post(endpoint_zapi, json=payload)
        
        # Verifica a resposta
        if resposta_zapi.status_code == 200:
            print(f"Sucesso, mensagem enviada para {nome}")
        else:
            print(f"Erro ao enviar mensagem para {nome}: {resposta_zapi.text}")
            
except Exception as e:
    print(f"Ocorreu um erro: {e}")

print ("Processo finalizado")