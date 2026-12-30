from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    },
    "definitions": {
        "ChamadoEntrada": {
            "type": "object",
            "properties": {
                "titulo": {"type": "string", "example": "Impressora sem conexão"},
                "descricao": {"type": "string", "example": "A impressora não aparece na rede."},
                "solicitante": {"type": "string", "example": "Ana"},
                "prioridade": {"type": "string", "example": "media"},
                "status": {"type": "string", "example": "aberto"}
            }
        },
        "Chamado": {
            "allOf": [
                {"$ref": "#/definitions/ChamadoEntrada"},
                {"type": "object", "properties": {"id": {"type": "integer", "example": 1}}}
            ]
        },
        "Erro": {
            "type": "object",
            "properties": {
                "message": {"type": "string", "example": "chamado não encontrado"}
            }
        }
    }
})

chamados = []
proximo_id = 1

"""
Rotas da Aplicação
"""


@app.get("/")
def inicio():
    return {"mensagem": "API de chamados em funcionamento"}, 200


@app.post("/chamados")
def create_chamado():
    """
    Cadastra um chamado.
    ---
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          $ref: '#/definitions/ChamadoEntrada'
    responses:
      201:
        description: Chamado criado.
        schema:
          type: object
          properties:
            message:
              type: string
              example: chamado criado
            chamado:
              $ref: '#/definitions/Chamado'
    """
    global proximo_id

    chamado = request.get_json()

    chamado["id"] = proximo_id
    chamados.append(chamado)
    proximo_id += 1

    return {"message": "chamado criado", "chamado": chamado}, 200


@app.get("/chamados")
def get_chamados():
    """
    Lista os chamados cadastrados.
    ---
    responses:
      200:
        description: Lista de chamados.
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return chamados


@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_Id(chamado_id):
    """
    Consulta um chamado pelo ID.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado.
    responses:
      200:
        description: Chamado encontrado.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"message": "chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """
    Substitui os dados de um chamado.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado.
      - name: dados
        in: body
        required: true
        description: Envie todos os campos, pois os omitidos serão apagados.
        schema:
          $ref: '#/definitions/ChamadoEntrada'
    responses:
      200:
        description: Chamado editado.
        schema:
          type: object
          properties:
            message:
              type: string
              example: chamado editado
            chamado:
              $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()
            dados["id"] = chamado_id
            chamados[indice] = dados

            return {"message": "chamado editado", "chamado": dados}, 200

    return {"message": "chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """
    Remove um chamado pelo ID.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador numérico do chamado.
    responses:
      204:
        description: Chamado removido com sucesso.
        schema:
          type: object
          properties:
            message:
              type: string
              example: chamado excluido com sucesso
      404:
        description: Chamado não encontrado.
        schema:
          $ref: '#/definitions/Erro'
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return {"message": "chamado excluido com sucesso"}, 200

    return {"message": "chamado não encontrado"}, 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
