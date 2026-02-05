from flask_restful import Resource
from flask import request
from services.instituicoes_service import InstituicaoService
from helpers.logging import logger

class InstituicaoListResource(Resource):
    def __init__(self):
        self.service = InstituicaoService()

    def get(self):
        data, status = self.service.listar_todas()
        logger.info(f"GET /instituicoes retornou status {status}")
        return data, status

    def post(self):
        dados = request.get_json()
        if not dados:
            return {"erro": "JSON inválido"}, 400

        data, status = self.service.criar(dados)
        logger.info(f"POST /instituicoes retornou status {status}")
        return data, status

class InstituicaoResource(Resource):
    def __init__(self):
        self.service = InstituicaoService()

    def get(self, id_instituicao):
        data, status = self.service.buscar_instituicao_por_id(id_instituicao)
        logger.info(f"GET /instituicoes/{id_instituicao} retornou status {status}")
        return data, status

    def put(self, id_instituicao):
        dados = request.get_json()
        data, status = self.service.atualizar(id_instituicao, dados)
        logger.info(f"PUT /instituicoes/{id_instituicao} retornou status {status}")
        return data, status

    def delete(self, id_instituicao):
        data, status = self.service.deletar(id_instituicao)
        logger.info(f"DELETE /instituicoes/{id_instituicao} retornou status {status}")
        return data, status
