from typing import List, Optional
from pydantic import BaseModel

class Perfil(BaseModel):
    id: int
    idade: int
    endereco: str

    class Config:
        from_attributes = True

class PerfilCreate(BaseModel):
    idade: int
    endereco: str

class Estudante(BaseModel):
    id: int
    nome: str
    perfil: Optional[Perfil] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True

class EstudanteCreate(BaseModel):
    nome:str
    email:str
    perfil: PerfilCreate

class Professor(BaseModel):
    id: int
    nome: str
    email: str

    class Config:
        from_attributes = True

class ProfessorCreate(BaseModel):
    nome: str
    email: str

class Disciplinas(BaseModel):
    id: int
    nome: str
    descricao: str
    professor_id: int

    class Config:
        from_attributes = True
    
class DisciplinaCreate(BaseModel):
    nome: str
    descricao: str
    professor_id: int
