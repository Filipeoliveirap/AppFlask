from flask_restful import Resource
from flask import request
from services.instituicoes_service import InstituicaoService
from helpers.logging import logger

class InstituicaoPaginadaResource(Resource):
    def __init__(self):
        self.service = InstituicaoService()

    def get(self):
        page = int(request.args.get("page", 1))
        page_size = int(request.args.get("page_size", 10))

        data, status = self.service.get_paginated(page, page_size)
        logger.info(f"GET /instituicoes/paginated retornou status {status}")
        return data, status

class InstituicaoRankingResource(Resource):
    def __init__(self):
        self.service = InstituicaoService()

    def get(self, ano):
        data, status = self.service.ranking_por_ano(ano)
        logger.info(f"GET /instituicoes/ranking/{ano} retornou status {status}")
        return data, status
