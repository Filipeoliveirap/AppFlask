from flask import Blueprint, request, jsonify
from services.usuarios_service import UsuarioService
from helpers.logging import logger

usuarios_bp = Blueprint("usuarios", __name__, url_prefix="/usuarios")

service = UsuarioService()

@usuarios_bp.get("/")
def listar():
    data, status = service.listar_todos()
    logger.info(f"requisição get usuarios/listar retornou status {status}")
    return jsonify(data), status

@usuarios_bp.post("/")
def criar():
    dados = request.get_json()
    data, status = service.criar(dados)
    logger.info(f"requisição post usuarios/criar retornou status {status}")
    return jsonify(data), status

@usuarios_bp.get("/<int:id_usuario>")
def buscar(id_usuario):
    data, status = service.buscar_por_id(id_usuario)
    logger.info(f"requisição get usuarios/buscar retornou status {status}")
    return jsonify(data), status

@usuarios_bp.put("/<int:id_usuario>")
def atualizar(id_usuario):
    dados = request.get_json()
    data, status = service.atualizar(id_usuario, dados)
    logger.info(f"requisição put usuarios/atualizar retornou status {status}")
    return jsonify(data), status

@usuarios_bp.delete("/<int:id_usuario>")
def deletar(id_usuario):
    data, status = service.deletar(id_usuario)
    logger.info(f"requisição delete usuarios/deletar retornou status {status}")
    return jsonify(data), status
