from datetime import datetime
from app.extensions import db

class Processo(db.Model):
    __tablename__ = 'processos'

    id = db.Column(db.Integer, primary_key=True)
    numero_processo = db.Column(db.String(50), nullable=False)
    ano = db.Column(db.Integer, default=datetime.now().year)
    modalidade = db.Column(db.String(50))
    orgao_id = db.Column(db.Integer, db.ForeignKey('orgaos.id'))
    solicitante_id = db.Column(db.Integer, db.ForeignKey('secretarias.id'))
    responsavel_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    objeto_resumo = db.Column(db.Text, nullable=False)
    justificativa_resumo = db.Column(db.Text)
    status = db.Column(db.String(20), default='RASCUNHO')
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    documentos = db.relationship('Documento', backref='processo', lazy=True)
    itens = db.relationship('ItemProcesso', backref='processo', lazy=True)

class ItemProcesso(db.Model):
    __tablename__ = 'itens_processo'

    id = db.Column(db.Integer, primary_key=True)
    processo_id = db.Column(db.Integer, db.ForeignKey('processos.id'))
    numero_item = db.Column(db.Integer)
    descricao = db.Column(db.Text)
    quantidade = db.Column(db.Float)
    unidade = db.Column(db.String(20))
    valor_unitario_estimado = db.Column(db.Float)

class Documento(db.Model):
    __tablename__ = 'documentos'

    id = db.Column(db.Integer, primary_key=True)
    processo_id = db.Column(db.Integer, db.ForeignKey('processos.id'))
    tipo = db.Column(db.String(50))
    conteudo_atual = db.Column(db.Text)

    versoes = db.relationship('VersaoDocumento', backref='documento', lazy=True)

class VersaoDocumento(db.Model):
    __tablename__ = 'versoes_documento'

    id = db.Column(db.Integer, primary_key=True)
    documento_id = db.Column(db.Integer, db.ForeignKey('documentos.id'))
    conteudo = db.Column(db.Text)
    criado_por = db.Column(db.String(50))
    prompt_utilizado = db.Column(db.Text)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)