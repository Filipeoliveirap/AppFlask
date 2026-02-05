class Usuario:
    def __init__(self, id=None, nome=None, cpf=None, nascimento=None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.nascimento = nascimento  
    def __repr__(self):
        return f'<Usuario {self.nome}, {self.cpf}, {self.nascimento}>'
    
    @staticmethod
    def from_row(row: dict):
        return Usuario(
            id=row["id"],
            nome=row["nome"],
            cpf=row["cpf"],
            nascimento=row["nascimento"]
        )
    
    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "cpf": self.cpf,
            "nascimento": self.nascimento.isoformat() if self.nascimento else None
        }

    def to_json(self):
        return self.to_dict()
