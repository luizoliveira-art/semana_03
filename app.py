from flask import Flask, jsonify, request

app = Flask(__name__)

lista_chamados = []
chamado_id = 0

"""
variáveis para salvar os dados =-> TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS DA APLICAÇÃO
"""


@app.get("/")
def inicio():
    # Rota inicial
    return {
        "mensagem": "API funcionando"
    }

@app.post("/chamados")
def create_chamado():
    # Salva o chamado 
    global chamados 
    global proximo_id

    chamado = request.get_json()

    chamados.append(chamado)

    proximo_id += 1 

    return {
        "message":"chamado criado",
        "chamado": chamado
    }, 200

@app.get("/chamados")
def read_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def read_chamados(chamado_id):
    # Retorna o chamado que tem id == chamado_id
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()
            dados["id"] = chamado_id
            
            chamados[indice] = dados 
            return {
                "message":"chamado editado",
                "chamado": dados
            }, 200
        
    return {"mensagem": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return {
                "message":"chamado removido com sucesso"
            },204
        
    return {"mensagem": "Chamado não encontrado"}, 404

# C.R.U.D Completo
# Create Read Update Delete
