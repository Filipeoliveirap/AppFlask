import os
from conexao import get_connection
from aplication import app

def create_tables():
    print("Iniciando criação")
    conn = get_connection()
    cursor = conn.cursor()

    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as f:
        cursor.execute(f.read())

    print("Inserindo usuário padrão")
    cursor.execute(
        "INSERT INTO tb_usuario (nome, cpf, nascimento) VALUES (%s, %s, %s)",
        ('João da Silva', '00011122255', '2025-10-30')
    )

    conn.commit()
    print("Fechar conexão")
    cursor.close()
    conn.close()

if __name__ == "__main__":
    with app.app_context():
        create_tables()
