from models.InstituicaoEnsino import InstituicaoEnsino

def calcular_total_matriculas(inst: InstituicaoEnsino) -> int:
    return sum([
        inst.qt_mat_bas or 0,
        inst.qt_mat_prof or 0,
        inst.qt_mat_eja or 0,
        inst.qt_mat_esp or 0,
        inst.qt_mat_fund or 0,
        inst.qt_mat_inf or 0,
        inst.qt_mat_med or 0,
        inst.qt_mat_zr_na or 0,
        inst.qt_mat_zr_rur or 0,
        inst.qt_mat_zr_urb or 0
    ])

def ordenar_por_ranking(instituicoes: list[InstituicaoEnsino]):
    return sorted(instituicoes, key=lambda x: x.qt_mat_total, reverse=True)


