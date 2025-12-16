from repository.instituicao_repository import InstituicaoRepository
from helpers.instituicao_utils import calcular_total_matriculas, ordenar_por_ranking
from models.InstituicaoEnsino import InstituicaoEnsino
from helpers.logging import logger
from marshmallow import ValidationError
from models.InstituicaoEnsinoSchema import InstituicaoEnsinoSchema

class InstituicaoService:
    def __init__(self):
        self.repository = InstituicaoRepository()
        self.schema = InstituicaoEnsinoSchema()

    def listar_todas(self):
        instituicoes = self.repository.find_all()

        for inst in instituicoes:
            inst.qt_mat_total = calcular_total_matriculas(inst)

        instituicoes = sorted(
            instituicoes,
            key=lambda x: (x.nu_ranking if x.nu_ranking is not None else 999999)
        )


        return [inst.to_json() for inst in instituicoes], 200

    def buscar_instituicao_por_id(self, id_instituicao: int):
        instituicao = self.repository.buscar_por_id(id_instituicao)
        if instituicao is None:
            return {"mensagem": "Instituição não encontrada."}, 404
        instituicao.qt_mat_total = calcular_total_matriculas(instituicao)

        return instituicao.to_json(), 200

    def criar(self, dados: dict):
        try:
            dados_validos = self.schema.load(dados)
            instituicao = InstituicaoEnsino(**dados_validos)
            instituicao.qt_mat_total = calcular_total_matriculas(instituicao)

            ranking = self.repository.calcular_novo_ranking(
                instituicao.qt_mat_total
            )

            self.repository.empurrar_ranking_para_baixo(ranking)
            instituicao.nu_ranking = ranking
            self.repository.create(instituicao)

            return instituicao.to_json(), 201

        except ValidationError as err:
            logger.warning(
                f"Validação falhou ao criar instituição: {err.messages}"
            )
            return err.messages, 400

        except Exception as e:
            logger.exception(
                "Erro inesperado ao criar instituição"
            )
            return {"erro": str(e)}, 500


    def atualizar(self, id_inst: int, dados: dict):
        inst_existente = self.repository.buscar_por_id(id_inst)
        if inst_existente is None:
            logger.error(f"Instituição com id {id_inst} não encontrada para atualização")
            return {"erro": "Instituição não encontrada"}, 404
        
        try:
            dados_validos = self.schema.load(dados, partial=True) 
        except ValidationError as err:
            logger.warning(f"Validação falhou ao atualizar instituição {id_inst}: {err.messages}")
            return err.messages, 400
        
        for campo, valor in dados_validos.items():
            setattr(inst_existente, campo, valor)

        novo_total = calcular_total_matriculas(inst_existente)

        inst_existente.qt_mat_total = novo_total
        ranking_novo = self.repository.calcular_novo_ranking(novo_total)

        inst_existente.nu_ranking = ranking_novo

        if not self.repository.update(id_inst, inst_existente):
            logger.error(f"erro ao atualizar instituicao com id {id_inst} no banco de dados")
            return {"erro": "Erro ao atualizar instituição"}, 500

        return inst_existente.to_json(), 200

    def deletar(self, id_inst: int):
        ranking_apagado = self.repository.buscar_ranking(id_inst)

        if not self.repository.delete(id_inst):
            logger.error(f"erro ao deletar instituicao com id {id_inst} no banco de dados")
            return {"erro": "Instituição não encontrada"}, 404

        self.repository.compactar_ranking_apos_delete(ranking_apagado)

        return {"mensagem": "Instituição removida"}, 200

    def _atualizar_ranking(self):

        todas = self.repository.find_all()

        for inst in todas:
            inst.qt_mat_total = calcular_total_matriculas(inst)

        ranking = ordenar_por_ranking(todas)

        for pos, inst in enumerate(ranking, start=1):
            inst.nu_ranking = pos
            self.repository.update(inst.id, inst)

    def get_paginated(self, page: int, page_size: int):
        resultado = self.repository.get_paginated(page, page_size)

        if resultado is None:
            logger.error("erro ao buscar instituicoes paginadas no banco de dados")
            return {"erro": "Erro ao buscar instituições paginadas"}, 500

        resultado["data"] = [inst.to_json() for inst in resultado["data"]]

        return resultado, 200

    def ranking_por_ano(self, ano: int):

        if ano not in [2022, 2023, 2024]:
            return {"erro": "Ano inválido. Use 2022, 2023 ou 2024."}, 400

        instituicoes = self.repository.buscar_por_ano(ano)
        if not instituicoes:
            logger.warning(f"Nenhuma instituição encontrada para o ano {ano}")
            return {"mensagem": "Nenhuma instituição encontrada para o ano especificado."}, 404

        for inst in instituicoes:
            inst.qt_mat_total = calcular_total_matriculas(inst)

        ordenadas = sorted(instituicoes, key=lambda x: x.qt_mat_total, reverse=True)

        top10 = ordenadas[:10]

        for pos, inst in enumerate(top10, start=1):
            inst.nu_ranking = pos

        return [inst.to_json() for inst in top10], 200
    def atualizar_ranking_completo(self) -> int:
        
        todas = self.repository.find_all()

        for inst in todas:
            inst.qt_mat_total = calcular_total_matriculas(inst)

        ranking = ordenar_por_ranking(todas)

        for pos, inst in enumerate(ranking, start=1):
            inst.nu_ranking = pos
            self.repository.update(inst.id, inst)

        return len(todas)

