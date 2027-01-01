from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal
from typing import List
from sqlalchemy.orm import joinedload

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/estudantes/', response_model = schemas.Estudante)
def criar_estudante(
    estudante: schemas.EstudanteCreate,
    db: Session = Depends(get_db)
):
    db_estudante = models.Estudante(
        nome = estudante.nome,
        perfil = models.Perfil(**estudante.perfil.model_dump()),
        email = estudante.email
    )
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model=List[schemas.Estudante])
def listar_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).options(
        joinedload(models.Estudante.perfil)
    ).all()
    return estudantes

@app.post('/professores/', response_model = schemas.Professor)
def criar_professor(
    professor: schemas.ProfessorCreate,
    db: Session = Depends(get_db)
):
    db_professor = models.Professor(
        nome = professor.nome,
        email = professor.email
    )
    db.add(db_professor)
    db.commit()
    db.refresh(db_professor)
    return db_professor

@app.get('/professores/', response_model=List[schemas.Professor])
def listar_professores(db: Session = Depends(get_db)):
    professores = db.query(models.Professor).all()
    return professores

@app.post('/disciplinas/', response_model = schemas.Disciplinas)
def criar_disciplina(
    disciplina: schemas.DisciplinaCreate,
    db: Session = Depends(get_db)
):
    db_disciplina = models.Disciplinas(**disciplina.model_dump())
    db.add(db_disciplina)
    db.commit()
    db.refresh(db_disciplina)
    return db_disciplina

@app.get('/disciplinas/', response_model=List[schemas.Disciplinas])
def listar_disciplinas(db: Session = Depends(get_db)):
    disciplinas = db.query(models.Disciplinas).all()
    return disciplinas

@app.delete('/disciplinas/{disciplinas_id}')
def deleter_disciplina(disciplinas_id: int, db: Session = Depends(get_db)):
    disciplina = db.query(models.Disciplinas).filter(models.Disciplinas.id == disciplinas_id).first()
    if not disciplina:
        raise HTTPException(status_code=404, detail='Disciplina não encontrada')
    nome_disciplina = disciplina.nome
    db.delete(disciplina)
    db.commit()
    return {'mensagem': f'Disciplina: | {nome_disciplina} | foi deletada!'}

@app.delete('/professores/{professor_id}')
def deletar_professor(professor_id: int, db: Session = Depends(get_db)):
    professor = db.query(models.Professor).filter(models.Professor.id == professor_id).first()
    if not professor:
        raise HTTPException(status_code=404, detail='Professor não encontrado')
    nome_professor = professor.nome
    db.delete(professor)
    db.commit()
    return {'mensagem': f'Professor: | {nome_professor} | foi deletado!'}

@app.delete('/estudantes/{estudante_id}')
def deletar_estudante(estudante_id: int, db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not estudante:
        raise HTTPException(status_code=404, detail='Estudante não encontrado')
    nome_estudante = estudante.nome
    db.delete(estudante)
    db.commit()
    return {'mensagem': f'Estudante: | {nome_estudante} | foi deletado!'}
