from helpers.database.conexao import get_connection
from models.InstituicaoEnsino import InstituicaoEnsino
from helpers.logging import logger

class InstituicaoRepository:

    def row_para_model(self, row):
        if row is None:
            return None

        return InstituicaoEnsino(
            id=row["id"],
            co_entidade=row["co_entidade"],
            no_entidade=row["no_entidade"],
            no_uf=row["no_uf"],
            sg_uf=row["sg_uf"],
            co_uf=row["co_uf"],
            no_municipio=row["no_municipio"],
            co_municipio=row["co_municipio"],
            no_mesorregiao=row["no_mesorregiao"],
            co_mesorregiao=row["co_mesorregiao"],
            no_microrregiao=row["no_microrregiao"],
            co_microrregiao=row["co_microrregiao"],
            no_regiao=row["no_regiao"],
            co_regiao=row["co_regiao"],
            nu_ano_censo=row["nu_ano_censo"],
            qt_mat_bas=row["qt_mat_bas"],
            qt_mat_prof=row["qt_mat_prof"],
            qt_mat_eja=row["qt_mat_eja"],
            qt_mat_esp=row["qt_mat_esp"],
            qt_mat_fund=row["qt_mat_fund"],
            qt_mat_inf=row["qt_mat_inf"],
            qt_mat_med=row["qt_mat_med"],
            qt_mat_zr_na=row["qt_mat_zr_na"],
            qt_mat_zr_rur=row["qt_mat_zr_rur"],
            qt_mat_zr_urb=row["qt_mat_zr_urb"],
            qt_mat_total=row["qt_mat_total"],
            nu_ranking=row["nu_ranking"]
        )

    def find_all(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tb_instituicao")
            rows = cursor.fetchall()
            if rows:
                logger.info(f"encontrou {len(rows)} instituicoes")
            else:
                logger.info("Nenhuma instituicao encontrada")

            return [self.row_para_model(row) for row in rows]
        except Exception as e:
            logger.error(f"Erro ao buscar instituicoes: {e}")
            return []
    def buscar_por_id(self, id_instituicao):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tb_instituicao WHERE id = %s", (id_instituicao,))
            row = cursor.fetchone()
            if row:
                logger.info(f"encontrou instituicao com id {id_instituicao}")
                return self.row_para_model(row)
            logger.warning(f"instituicao com id {id_instituicao} nao encontrada")
            return None 
        except Exception as e:
            logger.error(f"Erro ao buscar instituicao com id {id_instituicao}: {e}")
            return None
       
    def buscar_por_ano(self, ano):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tb_instituicao WHERE nu_ano_censo = %s", (ano,))
            rows = cursor.fetchall()
            if rows:
                logger.info(f"encontrou {len(rows)} instituicoes com ano {ano}")
                return [self.row_para_model(row) for row in rows]
            logger.warning(f"Nenhuma instituicao encontrada para o ano {ano}")
            return []
        except Exception as e:
            logger.error(f"Erro ao buscar instituicoes com ano {ano}: {e}")
            return []

    def create(self, inst: InstituicaoEnsino):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            logger.debug(f"Tentando criar instituição com dados: {inst.__dict__}")

            cursor.execute("""
                INSERT INTO tb_instituicao (
                    co_entidade, no_entidade, no_uf, sg_uf,
                    co_uf, no_municipio, co_municipio,
                    no_mesorregiao, co_mesorregiao,
                    no_microrregiao, co_microrregiao,
                    no_regiao, co_regiao,
                    nu_ano_censo,
                    qt_mat_bas, qt_mat_prof, qt_mat_eja, qt_mat_esp,
                    qt_mat_fund, qt_mat_inf, qt_mat_med,
                    qt_mat_zr_na, qt_mat_zr_rur, qt_mat_zr_urb,
                    qt_mat_total, nu_ranking
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                RETURNING id
            """, (
                inst.co_entidade, inst.no_entidade, inst.no_uf, inst.sg_uf,
                inst.co_uf, inst.no_municipio, inst.co_municipio,
                inst.no_mesorregiao, inst.co_mesorregiao,
                inst.no_microrregiao, inst.co_microrregiao,
                inst.no_regiao, inst.co_regiao,
                inst.nu_ano_censo,
                inst.qt_mat_bas, inst.qt_mat_prof, inst.qt_mat_eja, inst.qt_mat_esp,
                inst.qt_mat_fund, inst.qt_mat_inf, inst.qt_mat_med,
                inst.qt_mat_zr_na, inst.qt_mat_zr_rur, inst.qt_mat_zr_urb,
                inst.qt_mat_total, inst.nu_ranking
            ))

            conn.commit()
            inst.id = cursor.fetchone()[0]

            if inst.id:
                logger.info(f"criou instituicao com id {inst.id}")
            return inst

        except Exception as e:
            logger.error(f"Erro ao criar instituicao {inst.no_entidade}: {e}")
            return None

        


    def update(self, id_instituicao, inst):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE tb_instituicao SET 
                    co_entidade=%s, no_entidade=%s, no_uf=%s, sg_uf=%s,
                    co_uf=%s, no_municipio=%s, co_municipio=%s,
                    no_mesorregiao=%s, co_mesorregiao=%s,
                    no_microrregiao=%s, co_microrregiao=%s,
                    no_regiao=%s, co_regiao=%s,
                    nu_ano_censo=%s,
                    qt_mat_bas=%s, qt_mat_prof=%s, qt_mat_eja=%s, qt_mat_esp=%s,
                    qt_mat_fund=%s, qt_mat_inf=%s, qt_mat_med=%s,
                    qt_mat_zr_na=%s, qt_mat_zr_rur=%s, qt_mat_zr_urb=%s,
                    qt_mat_total=%s, nu_ranking=%s
                WHERE id=%s
            """, (
                inst.co_entidade, inst.no_entidade, inst.no_uf, inst.sg_uf,
                inst.co_uf, inst.no_municipio, inst.co_municipio,
                inst.no_mesorregiao, inst.co_mesorregiao,
                inst.no_microrregiao, inst.co_microrregiao,
                inst.no_regiao, inst.co_regiao,
                inst.nu_ano_censo,
                inst.qt_mat_bas, inst.qt_mat_prof, inst.qt_mat_eja, inst.qt_mat_esp,
                inst.qt_mat_fund, inst.qt_mat_inf, inst.qt_mat_med,
                inst.qt_mat_zr_na, inst.qt_mat_zr_rur, inst.qt_mat_zr_urb,
                inst.qt_mat_total, inst.nu_ranking,
                id_instituicao
            ))

            conn.commit()
            atualizado = cursor.rowcount > 0
            return atualizado
        except Exception as e:
            logger.error(f"Erro ao atualizar instituicao com id {id_instituicao}: {e}")
            return False

    def delete(self, id_instituicao):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tb_instituicao WHERE id=%s", (id_instituicao,))
            conn.commit()
            removido = cursor.rowcount > 0
            if removido:
                logger.info(f"removeu instituicao com id {id_instituicao}")
            return removido
        except Exception as e:
            logger.error(f"Erro ao remover instituicao com id {id_instituicao}: {e}")
            return False

    def get_paginated(self, page, page_size):
        try:
            conn = get_connection()
            cursor = conn.cursor()

            offset = (page - 1) * page_size

            cursor.execute("SELECT * FROM tb_instituicao LIMIT %s OFFSET %s", (page_size, offset))
            rows = cursor.fetchall()
            data = [self.row_para_model(row) for row in rows]

            cursor.execute("SELECT COUNT(*) AS total FROM tb_instituicao")
            total = cursor.fetchone()["total"]

            logger.info(f"buscou pagina {page} de instituicoes com tamanho {page_size}")

            total_pages = (total + page_size - 1) // page_size

            return {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": total_pages,
                "data": data
            }
        except Exception as e:
            logger.error(f"Erro ao buscar instituicoes paginadas: {e}")
            return {}
    def calcular_novo_ranking(self, qt_total):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*) + 1 AS pos
            FROM tb_instituicao
            WHERE qt_mat_total > %s
        """, (qt_total,))

        row = cursor.fetchone()
        return row["pos"] if row else 1
    
    def empurrar_ranking_para_baixo(self, ranking):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE tb_instituicao
            SET nu_ranking = nu_ranking + 1
            WHERE nu_ranking >= %s
        """, (ranking,))

        conn.commit()
    
    def compactar_ranking_apos_delete(self, ranking_apagado):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE tb_instituicao
            SET nu_ranking = nu_ranking - 1
            WHERE nu_ranking > %s
        """, (ranking_apagado,))

        conn.commit()
    def buscar_ranking(self, id_inst):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT nu_ranking FROM tb_instituicao WHERE id = %s", (id_inst,))
        row = cursor.fetchone()
        return row["nu_ranking"] if row else None
