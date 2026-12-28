from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import SessionLocal, engine

# Cria as tabelas no PostgreSQL (caso não exista)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/estudantes/', response_model=schemas.EstudanteResponse, status_code=201)
def criar_estudante(
        estudante: schemas.EstudanteCreate, 
        db: Session = Depends(get_db)):
    db_estudante = models.Estudante(**estudante.model_dump())
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model= List[schemas.EstudanteResponse])
def ler_estudantes(db: Session = Depends(get_db)):
    students = db.query(models.Estudante).all()
    return students

@app.post('/matriculas/', response_model= schemas.MatriculaResponse, status_code=201)
def criar_matricula(
    matricula: schemas.MatriculaCreate,
    db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == matricula.estudante_id).first()
    db_matricula = models.Matricula(**matricula.model_dump())
    if not estudante:
        raise HTTPException(status_code=404, detail='Estudante não encontrado')
    db.add(db_matricula)
    db.commit()
    db.refresh(db_matricula)
    return db_matricula

@app.get('/matriculas/', response_model= List[schemas.MatriculaResponse])
def ler_matriculas(db: Session = Depends(get_db)):
    matriculas = db.query(models.Matricula).all()
    return matriculas

#DESAFIO ALURA - LISTAR ESTUDANTES
@app.get('/estudantes/{estudante_id}', response_model=schemas.EstudanteResponse)
def ler_estudante(
    estudante_id: int,
    db: Session = Depends(get_db)
):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not estudante:
        raise HTTPException(status_code=404, detail='Estudante não encontrado')
    return estudante

#DESAFIO DO DELETE 

@app.delete('/matriculas/{matricula_id}')
def deletar_matricula(matricula_id: int, db: Session = Depends(get_db)):
    matricula = db.query(models.Matricula).filter(models.Matricula.id == matricula_id).first()
    if not matricula:
        raise HTTPException(status_code=404, detail='Matricula não encontrada')
    nome_disciplina = matricula.nome_disciplina
    db.delete(matricula)
    db.commit()
    return {'mensagem': f'Matricula: | {nome_disciplina} | foi deletada!'}

 


    