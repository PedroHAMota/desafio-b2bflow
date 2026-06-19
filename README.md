# Desafio B2BFlow - Integração Supabase e Z-API

Projeto desenvolvido para a 1º etapa do processo seletivo

## Tecnologias Usadas
* Pyhon
* Supabase
* Z-API
* python-dotenv

## Setup da Tabela (supabase)
Para que o código funcione é necessario criar uma tabela no supabase chamada "contatos" com as seguintes colunas:
`id` (uuid gerado automaticamente)
`nome` (text)
`telefone` (text) - *Obrigatório inserir com DDI e DDD (ex: 5511999999999)*

## Variaveis de Ambiente (.env)
Crie um arquivo chamado `.env` na raiz do projeto contendo as suas chaves das APIs:

```env
SUPABASE_URL="sua_url_aqui"
SUPABASE_KEY="sua_chave_anon_publica"
ZAPI_INSTANCE="seu_id_da_instance_zapi"
ZAPO_TOKEN="seu_token"

------------------------------------------------------

Como rodar o projeto

1 - Clone o repositório:
git clone https://github.com/PedroHAMota/desafio-b2bflow.git

2 - Acessa a pasta do projeto e crie um ambiente virtual:
python -m venv venv

3 - Ative o ambiente virtual:
Windows: venv\Scripts\activate
Mac/Linux: source venv/bin/activate

4 - instale as dependencias:
pip install -r requirements.txt

5 - execute o sript:
python main.py