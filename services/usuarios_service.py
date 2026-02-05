from repository.usuario_repository import UsuarioRepository
from models.Usuario import Usuario
from models.UsuarioSchema import UsuarioSchema
from marshmallow import ValidationError
from helpers.logging import logger
class UsuarioService:
    def __init__(self):
        self.repository = UsuarioRepository()
        self.schema = UsuarioSchema()

    def listar_todos(self):
        usuarios = self.repository.find_all()
        return [u.to_json() for u in usuarios], 200

    def buscar_por_id(self, id_usuario: int):
        usuario = self.repository.find_by_id(id_usuario)
        if usuario is None:
            return {"erro": "Usuário não encontrado"}, 404
        return usuario.to_json(), 200

    def criar(self, dados: dict):
        try:
            dados_validos = self.schema.load(dados)
        except ValidationError as err:
            logger.warning(f"erro de validacao ao criar usuario: {err.messages}")
            return err.messages, 400

        usuario = Usuario(**dados_validos)

        novo_usuario = self.repository.create(usuario)
        if novo_usuario is None:
            logger.error(f"erro ao criar usuario {usuario.nome} no banco de dados")
            return {"erro": "Erro ao criar usuário"}, 500

        usuario.id = novo_usuario.id
        logger.info(f"criou usuario com id {usuario.id}")
        return self.schema.dump(usuario), 201
    def atualizar(self, id_usuario: int, dados: dict):
        logger.info(f"dados recebidos para atualizar: {dados}")
        try:
            dados_validos = self.schema.load(dados, partial=True)  # <--- aqui
            logger.info(f"dados validados para atualizar usuario com id {id_usuario}")
        except ValidationError as err:
            logger.warning(f"erro de validacao ao atualizar usuario: {err.messages}")
            return err.messages, 400

        usuario_existente = self.repository.find_by_id(id_usuario)
        if usuario_existente is None:
            return {"erro": "Usuário não encontrado"}, 404

        # Atualiza apenas os campos enviados
        for campo, valor in dados_validos.items():
            setattr(usuario_existente, campo, valor)

        if not self.repository.update(id_usuario, usuario_existente):
            logger.error(f"erro ao atualizar usuario com id {id_usuario} no banco de dados")
            return {"erro": "Usuário não encontrado"}, 404

        return usuario_existente.to_json(), 200

    def deletar(self, id_usuario: int):
        if not self.repository.delete(id_usuario):
            return {"erro": "Usuário não encontrado"}, 404
        return {"mensagem": "Usuário removido"}, 200
