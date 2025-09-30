from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine('sqlite:///meubanco.db') # cria o banco de dados
Session = sessionmaker(bind=db)             # cria a seção
session = Session()                         # inicia a seção

Base = declarative_base()

# Tabelas
class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column('id_usuario', Integer, primary_key=True, autoincrement=True)
    nome = Column('nome', String, nullable=False)
    email = Column('email', String, nullable=False)
    senha = Column('senha', String, nullable=False)
    ativo = Column('ativo', Boolean, nullable=False)

    def __init__(self, nome, email, senha, ativo=True):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo


class Livro(Base):
    __tablename__ = "livros"

    id_livro = Column('id_livro', Integer, primary_key=True, autoincrement=True)
    titulo = Column('titulo', String, nullable=False)
    qtd_paginas = Column('qtd_paginas', Integer, nullable=False)
    
    alugado_por = Column('alugado_por', ForeignKey('usuarios.id_usuario'))

    def __init__(self, titulo, qtd_paginas, alugado_por):
        self.titulo = titulo
        self.qtd_paginas = qtd_paginas
        self.alugado_por = alugado_por

Base.metadata.create_all(bind=db)

# CRUD  -> CREATE, READ, UPDATE, DELETE

# CREATE
usuario = Usuario(nome='tiago', email='tiago@email.com', senha='senhaboa', ativo=True)
session.add(usuario)
session.commit()

# READ
lista_usuario = session.query(Usuario).all()
print(lista_usuario[0].nome)

# UPDATE 
lista_usuario[0].nome = "tiago oliveira"
session.add(lista_usuario[0])
session.commit()

# DELETE 
usuario_deletar = session.query(Usuario).filter_by(id_usuario=2).first()
session.delete(usuario_deletar)
session.commit()