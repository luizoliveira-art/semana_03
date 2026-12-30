# semana_03
continuação desse repositório https://github.com/luizoliveira-art/semana_02

# Nome completo do estudante: 
LUIZ FELIPE LANDIM MACEDO OLIVEIRA

# Objetivo do projeto: 
Completar o CRUD de chamados em memória, documentar suas operações com Flasgger e realizar testes manuais pela Swagger UI.

Nas videoaulas, o professor demonstrará a documentação de algumas rotas. Você deverá aplicar o mesmo padrão para completar a documentação de todas as operações exigidas.

# Como instalar as dependências com uv sync --locked:
Digitar no terminal: 
pip install Flask 
pip install uv
uv add Flasgger

uv init --no-workspace
uv add flask flasgger

# Como executar a aplicação:
Digitar no terminal: 
uv run flask --app app run --host=0.0.0.0 --port=5000

na url, digite:
http://127.0.0.1:5000/apidocs

# Funções
POST /chamados	Cadastrar e retornar o chamado criado com HTTP 201.
GET /chamados	Retornar todos os chamados em um array JSON com HTTP 200. Sem registros, retornar [].
GET /chamados/{id}	Retornar o chamado correspondente com HTTP 200, ou HTTP 404 quando não existir.
PUT /chamados/{id}	Atualizar os campos editáveis, preservar o ID e retornar o chamado atualizado com HTTP 200. Para ID inexistente, retornar 404.
DELETE /chamados/{id}	Remover o chamado e retornar HTTP 204, sem corpo. Para ID inexistente, retornar 404.

# Resposta esperada
1	Listar sem registros = 200 e array vazio.
2	Cadastrar dois chamados diferentes	- 201 em ambos, com IDs distintos e status inicial aberto.
3	Listar os chamados	- Os dois registros cadastrados.
4	Consultar cada chamado pelo ID	- 200 e os dados correspondentes.
5	Atualizar o primeiro chamado	- 200, mesmo ID e campos atualizados.
6	Consultar os dois chamados novamente	- Primeiro atualizado e segundo preservado.
7	Excluir o primeiro chamado	- 204, sem corpo.
8	Consultar o chamado excluído	- 404 e mensagem JSON informando que não foi encontrado.
9	Listar novamente	= Apenas o segundo chamado.
10	Atualizar e excluir um ID inexistente	= 404 em ambas as operações, sem alterar os registros existentes.

# Feliz final de ano
