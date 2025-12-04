from app import app
from services.instituicoes_service import InstituicaoService

if __name__ == "__main__":
    print("Iniciando cálculo completo de ranking...")

    service = InstituicaoService()

    with app.app_context():
        qtd = service.atualizar_ranking_completo()

    print(f"Ranking recalculado e salvo para {qtd} instituições!")
