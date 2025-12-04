import csv
from conexao import get_connection
import os

CAMINHO_CSV = os.path.join(os.path.dirname(__file__), "microdados_ed_basica_2023.csv")

CAMPOS = [
    "CO_ENTIDADE",
    "NO_ENTIDADE",
    "NO_UF",
    "SG_UF",
    "CO_UF",
    "NO_MUNICIPIO",
    "CO_MUNICIPIO",
    "NO_MESORREGIAO",
    "CO_MESORREGIAO",
    "NO_MICRORREGIAO",
    "CO_MICRORREGIAO",
    "NO_REGIAO",
    "CO_REGIAO",
    "NU_ANO_CENSO",
    "QT_MAT_BAS",
    "QT_MAT_PROF",
    "QT_MAT_EJA",
    "QT_MAT_ESP",
    "QT_MAT_FUND",
    "QT_MAT_INF",
    "QT_MAT_MED",
    "QT_MAT_ZR_NA",
    "QT_MAT_ZR_RUR",
    "QT_MAT_ZR_URB"
]

def converter_int(valor):
    try:
        if valor is None or valor == "":
            return None
        return int(valor)
    except ValueError:
        return None


def importar_dados():
    conn = get_connection()
    cursor = conn.cursor()

    with open(CAMINHO_CSV, "r", encoding="latin1") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        registros = []
        for linha in leitor:
            dados = []

            for campo in CAMPOS:
                valor = linha.get(campo)

                if campo.startswith("QT_") or campo.startswith("CO_") or campo.startswith("NU_"):
                    dados.append(converter_int(valor))
                else:
                    dados.append(valor)
            total = (
                converter_int(linha.get("QT_MAT_BAS")) or 0
            ) + (converter_int(linha.get("QT_MAT_PROF")) or 0) \
              + (converter_int(linha.get("QT_MAT_EJA")) or 0) \
              + (converter_int(linha.get("QT_MAT_ESP")) or 0) \
              + (converter_int(linha.get("QT_MAT_FUND")) or 0) \
              + (converter_int(linha.get("QT_MAT_INF")) or 0) \
              + (converter_int(linha.get("QT_MAT_MED")) or 0)

            dados.append(total)
            dados.append(None)  

            registros.append(tuple(dados))

    placeholders = ",".join(["?"] * (len(CAMPOS) + 2))
    sql = f"""
        INSERT INTO tb_instituicao (
            {",".join([campo.lower() for campo in CAMPOS])},
            qt_mat_total,
            nu_ranking
        ) VALUES ({placeholders})
    """

    cursor.executemany(sql, registros)
    conn.commit()
    conn.close()

    print(f"Importação concluída: {len(registros)} registros inseridos.")


if __name__ == "__main__":
    importar_dados()
