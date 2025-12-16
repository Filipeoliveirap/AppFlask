from helpers.database.conexao import get_connection
from models.Usuario import Usuario
from helpers.logging import logger
class UsuarioRepository:

    def find_all(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tb_usuario")

            rows = cursor.fetchall()
            logger.info(f"buscou todos os usuários, total: {len(rows)}")
            return [Usuario.from_row(row) for row in rows]
        except Exception as e:
            logger.error(f"Erro ao buscar usuários: {e}")
            return []

    def find_by_id(self, id_usuario: int):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM tb_usuario WHERE id = %s", (id_usuario,))
            row = cursor.fetchone()

            if row:
                return Usuario.from_row(row)
            return None
        except Exception as e:
            logger.error(f"Erro ao buscar usuário por id: {e}")
            return None

    def create(self, usuario: Usuario):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO tb_usuario (nome, cpf, nascimento)
                VALUES (%s, %s, %s)
                RETURNING id
            """, (usuario.nome, usuario.cpf, usuario.nascimento))

            conn.commit()
            usuario.id = cursor.fetchone()["id"]
            return usuario
        except Exception as e:
            logger.error(f"Erro ao criar usuário: {e}")
            return None

    def update(self, id_usuario: int, usuario: Usuario):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE tb_usuario
                SET nome=%s, cpf=%s, nascimento=%s
                WHERE id = %s
            """, (usuario.nome, usuario.cpf, usuario.nascimento, id_usuario))

            conn.commit()
            updated = cursor.rowcount > 0
            return updated
        except Exception as e:
            logger.error(f"Erro ao atualizar usuário: {e}")
            return False

    def delete(self, id_usuario: int):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("DELETE FROM tb_usuario WHERE id = %s", (id_usuario,))
            conn.commit()
            deleted = cursor.rowcount > 0
            return deleted

        except Exception as e:
            logger.error(f"Erro ao deletar usuário: {e}")
            return False
