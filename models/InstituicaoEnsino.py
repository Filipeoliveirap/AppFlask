class InstituicaoEnsino:
    def __init__(self, co_entidade, no_entidade, no_uf, sg_uf, co_uf, no_municipio, co_municipio , no_mesorregiao, co_mesorregiao,
    no_microrregiao, co_microrregiao, no_regiao, co_regiao, nu_ano_censo, qt_mat_bas, qt_mat_prof, qt_mat_eja, qt_mat_esp,qt_mat_fund,qt_mat_inf, qt_mat_med, qt_mat_zr_na, qt_mat_zr_rur, qt_mat_zr_urb, qt_mat_total=None, nu_ranking=None, id=None):
        self.id = id
        self.co_entidade = co_entidade
        self.no_entidade = no_entidade
        self.no_uf = no_uf
        self.sg_uf = sg_uf
        self.co_uf = co_uf
        self.no_municipio = no_municipio
        self.co_municipio = co_municipio
        self.no_mesorregiao = no_mesorregiao
        self.co_mesorregiao = co_mesorregiao
        self.no_microrregiao = no_microrregiao
        self.co_microrregiao = co_microrregiao
        self.no_regiao = no_regiao
        self.co_regiao = co_regiao
        self.nu_ano_censo = nu_ano_censo
        self.qt_mat_bas = qt_mat_bas
        self.qt_mat_prof = qt_mat_prof
        self.qt_mat_eja = qt_mat_eja
        self.qt_mat_esp = qt_mat_esp
        self.qt_mat_fund = qt_mat_fund
        self.qt_mat_inf = qt_mat_inf
        self.qt_mat_med = qt_mat_med
        self.qt_mat_zr_na = qt_mat_zr_na
        self.qt_mat_zr_rur = qt_mat_zr_rur
        self.qt_mat_zr_urb = qt_mat_zr_urb
        self.qt_mat_total = qt_mat_total
        self.nu_ranking = nu_ranking
        
    def __repr__(self):
        return f'<InstituicaoEnsino {self.id} - {self.no_entidade}>'

    def to_json(self):
        return {
            "id": self.id,
            "co_entidade": int(self.co_entidade),
            "no_entidade": self.no_entidade,
            "no_uf": self.no_uf,
            "sg_uf": self.sg_uf,
            "co_uf": self.co_uf,
            "no_municipio": self.no_municipio,
            "co_municipio": self.co_municipio,
            "no_mesorregiao": self.no_mesorregiao,
            "co_mesorregiao": self.co_mesorregiao,
            "no_microrregiao": self.no_microrregiao,
            "co_microrregiao": self.co_microrregiao,
            "no_regiao": self.no_regiao,
            "co_regiao": self.co_regiao,
            "nu_ano_censo": int(self.nu_ano_censo),
            "qt_mat_bas": int(self.qt_mat_bas) if self.qt_mat_bas is not None else 0,
            "qt_mat_prof": int(self.qt_mat_prof) if self.qt_mat_prof is not None else 0,
            "qt_mat_eja": int(self.qt_mat_eja) if self.qt_mat_eja is not None else 0,
            "qt_mat_esp": int(self.qt_mat_esp) if self.qt_mat_esp is not None else 0,
            "qt_mat_fund": int(self.qt_mat_fund) if self.qt_mat_fund is not None else 0,
            "qt_mat_inf": int(self.qt_mat_inf) if self.qt_mat_inf is not None else 0,
            "qt_mat_med": int(self.qt_mat_med) if self.qt_mat_med is not None else 0,
            "qt_mat_zr_na": int(self.qt_mat_zr_na) if self.qt_mat_zr_na is not None else 0,
            "qt_mat_zr_rur": int(self.qt_mat_zr_rur) if self.qt_mat_zr_rur is not None else 0,
            "qt_mat_zr_urb": int(self.qt_mat_zr_urb) if self.qt_mat_zr_urb is not None else 0,
            "qt_mat_total": int(self.qt_mat_total) if self.qt_mat_total is not None else 0,
            "nu_ranking": int(self.nu_ranking) if self.nu_ranking is not None else 0,
        }
