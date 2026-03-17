from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Hello API",
    description="API tutorial para estudantes avançados - LAB365",
    version="1.0.0"
)

# Modelo de dados para usuário
class User(BaseModel):
    id: int
    name: str
    email: str

# Banco de dados simulado
users_db: List[User] = [
    User(id=1, name="João Silva", email="joao@example.com"),
    User(id=2, name="Maria Santos", email="maria@example.com"),
]

# Contador para IDs
next_id = 3


@app.get("/", tags=["Root"], include_in_schema=False)
def read_root():
    """
    Redireciona automaticamente para a documentação interativa
    """
    return RedirectResponse(url="/docs")


@app.get("/users", response_model=List[User], tags=["Users"])
def get_users():
    """
    Retorna todos os usuários cadastrados
    """
    return users_db


@app.get("/users/{user_id}", response_model=User, tags=["Users"])
def get_user(user_id: int):
    """
    Retorna um usuário específico pelo ID
    """
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuário não encontrado")


@app.post("/users", response_model=User, status_code=201, tags=["Users"])
def create_user(user: User):
    """
    Cria um novo usuário, validando duplicidade de ID e gerando ID automático quando necessário.
    """
    global next_id

    id_already_exists = any(existing_user.id == user.id for existing_user in users_db)
    if id_already_exists:
        raise HTTPException(status_code=400, detail="ID já existe")

    # Convencao atual: id=0 indica que a API deve gerar o proximo ID.
    if user.id == 0:
        generated_id = next_id
        user.id = generated_id
        next_id += 1

    users_db.append(user)
    return user


@app.get("/health", tags=["Health"])
def health_check():
    """
    Verifica o status da API
    """
    return {
        "status": "healthy",
        "total_users": len(users_db)
    }
