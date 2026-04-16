from db import db

class Cachorro(db.Model):
    __tablename__ = 'cachorro'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    raca = db.Column(db.String(80), nullable=False)
    idade = db.Column(db.Integer, nullable=False)

    def json(self):
        return {
            'modelo': self.nome,
            'marca': self.raça,
            'ano': self.idade
        }