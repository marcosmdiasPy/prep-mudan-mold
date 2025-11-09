from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Maquina(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    molde_atual = db.Column(db.String(50))
    checklists = db.relationship('Checklist', backref='maquina', lazy=True)

class Molde(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    tempo_padrao = db.Column(db.Integer, default=20)
    problemas_comuns = db.Column(db.String(200))

class Checklist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    maquina_id = db.Column(db.Integer, db.ForeignKey('maquina.id'), nullable=False)
    item = db.Column(db.String(100), nullable=False)
    status = db.Column(db.Boolean, default=False)
