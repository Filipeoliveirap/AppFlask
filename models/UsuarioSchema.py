from marshmallow import fields, validates, ValidationError
import re
from datetime import datetime
from extensions import ma

class UsuarioSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    nome = fields.Str(required=True, error_messages={"required": "O nome é obrigatório."})
    cpf = fields.Str(required=True, error_messages={"required": "O CPF é obrigatório."})
    nascimento = fields.Date(required=True, error_messages={"required": "A data de nascimento é obrigatória."})

    @validates("cpf")
    def validar_cpf(self, value, **kwargs):
        cpf_limpo = re.sub(r'\D', '', value)
        if len(cpf_limpo) != 11 or cpf_limpo == cpf_limpo[0] * 11:
            raise ValidationError("CPF inválido.")

    @validates("nome")
    def validar_nome(self, value, **kwargs):
        if len(value) < 3:
            raise ValidationError("O nome deve ter pelo menos 3 caracteres.")

    @validates("nascimento")
    def validar_nascimento(self, value, **kwargs):
        if value > datetime.now().date():
            raise ValidationError("A data de nascimento não pode ser no futuro.")
