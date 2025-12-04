from flask import Blueprint, request, jsonify
from services.instituicoes_service import InstituicaoService
from helpers.logging import logger

instituicoes_bp = Blueprint("instituicoes", __name__, url_prefix="/instituicoes")
service = InstituicaoService()

@instituicoes_bp.get("/")
def listar():
    data, status = service.listar_todas()
    logger.info(f"requisição get instituicoes/listar retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.post("/")
def criar():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "JSON inválido"}), 400
    data, status = service.criar(dados)
    logger.info(f"requisição post instituicoes/criar retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.get("/<int:id_instituicao>")
def buscar(id_instituicao):
    data, status = service.buscar_instituicao_por_id(id_instituicao)
    logger.info(f"requisição get instituicoes/buscar retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.put("/<int:id_instituicao>")
def atualizar(id_instituicao):
    dados = request.get_json()
    data, status = service.atualizar(id_instituicao, dados)
    logger.info(f"requisição put instituicoes/atualizar retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.delete("/<int:id_instituicao>")
def deletar(id_instituicao):
    data, status = service.deletar(id_instituicao)
    logger.info(f"requisição delete instituicoes/deletar retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.get("/paginated")
def listar_paginado():
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 10))
    data, status = service.get_paginated(page, page_size)
    logger.info(f"requisição get instituicoes/paginated retornou status {status}")
    return jsonify(data), status

@instituicoes_bp.get("/ranking/<int:ano>")
def ranking(ano): 
    data, status = service.ranking_por_ano(ano)
    logger.info(f"requisição get instituicoes/ranking retornou status {status}")
    return jsonify(data), status

