from flask_restful import Resource
from flask import request
from services.usuarios_service import UsuarioService
from helpers.logging import logger


class UsuarioListResource(Resource):
    def __init__(self):
        self.service = UsuarioService()

    def get(self):
        data, status = self.service.listar_todos()
        logger.info(f"GET /usuarios retornou status {status}")
        return data, status

    def post(self):
        dados = request.get_json()
        data, status = self.service.criar(dados)
        logger.info(f"POST /usuarios retornou status {status}")
        return data, status

class UsuarioResource(Resource):
    def __init__(self):
        self.service = UsuarioService()

    def get(self, id_usuario):
        data, status = self.service.buscar_por_id(id_usuario)
        logger.info(f"GET /usuarios/{id_usuario} retornou status {status}")
        return data, status

    def put(self, id_usuario):
        dados = request.get_json()
        data, status = self.service.atualizar(id_usuario, dados)
        logger.info(f"PUT /usuarios/{id_usuario} retornou status {status}")
        return data, status

    def delete(self, id_usuario):
        data, status = self.service.deletar(id_usuario)
        logger.info(f"DELETE /usuarios/{id_usuario} retornou status {status}")
        return data, status
