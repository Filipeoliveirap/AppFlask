
from marshmallow import fields
from flask_marshmallow import Marshmallow

ma = Marshmallow()
class InstituicaoEnsinoSchema(ma.Schema):
    no_entidade = fields.Str(required=True, error_messages={"required": "O nome da entidade é obrigatório."})
    co_entidade = fields.Int(required=True, error_messages={"required": "O código da entidade é obrigatório."})
    no_uf = fields.Str(required=True, error_messages={"required": "O nome da UF é obrigatório."})
    sg_uf = fields.Str(required=True, error_messages={"required": "A sigla da UF é obrigatória."})
    co_uf = fields.Int(required=True, error_messages={"required": "O código da UF é obrigatório."})
    no_municipio = fields.Str(required=True, error_messages={"required": "O nome do município é obrigatório."})
    co_municipio = fields.Int(required=True, error_messages={"required": "O código do município é obrigatório."})
    no_mesorregiao = fields.Str(required=True, error_messages={"required": "O nome da mesorregião é obrigatório."})
    co_mesorregiao = fields.Int(required=True, error_messages={"required": "O código da mesorregião é obrigatório."})
    no_microrregiao = fields.Str(required=True, error_messages={"required": "O nome da microrregião é obrigatório."})
    co_microrregiao = fields.Int(required=True, error_messages={"required": "O código da microrregião é obrigatório."})
    nu_ano_censo = fields.Int(required=True, error_messages={"required": "O ano do censo é obrigatório."})
    no_regiao = fields.Str(required=True, error_messages={"required": "O nome da região é obrigatório."})
    co_regiao = fields.Int(required=True, error_messages={"required": "O código da região é obrigatório."})
    qt_mat_bas = fields.Int()
    qt_mat_prof = fields.Int()
    qt_mat_eja = fields.Int()
    qt_mat_esp = fields.Int()
    qt_mat_fund = fields.Int()
    qt_mat_inf = fields.Int()
    qt_mat_med = fields.Int()
    qt_mat_zr_na = fields.Int()
    qt_mat_zr_rur = fields.Int()
    qt_mat_zr_urb = fields.Int()
    

