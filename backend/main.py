
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import date

# Cria a aplicação FastAPI
app = FastAPI(
    title="API CRUD Essencial",
    description="Uma API base para operações de Criar, Ler, Atualizar e Deletar.",
    version="1.0.0"
)

# Configuração do CORS (Cross-Origin Resource Sharing)
# Isso permite que o frontend (rodando em outra porta/URL) acesse esta API.
origins = ["*"] # Permitindo todas as origens para desenvolvimento

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"], # Permite todos os métodos (GET, POST, etc.)
    allow_headers=["*"], # Permite todos os cabeçalhos
)

# --- Modelos de Dados (usando Pydantic) ---

class Task(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    completed: bool = False
    priority: str = "Média"
    due_date: Optional[date] = None

class TaskCreate(BaseModel):
    name: str
    description: Optional[str] = None
    completed: Optional[bool] = False
    priority: Optional[str] = "Média"
    due_date: Optional[date] = None

# --- "Banco de Dados" em Memória ---

# Usaremos uma lista simples como nosso banco de dados em memória.
# O dicionário simula uma tabela de tarefas.
db = {
    "tasks": [
        Task(id=1, name="Aprender FastAPI", description="Estudar a documentação oficial.", completed=True, priority="Alta", due_date=date(2025, 10, 26)),
        Task(id=2, name="Criar um frontend", description="Usar HTML, CSS e JavaScript.", completed=False, priority="Média", due_date=date(2025, 10, 28)),
    ]
}

# Contador para gerar IDs únicos
next_task_id = 3

# --- Endpoints da API ---

@app.get("/", tags=["Root"])
def read_root():
    """Endpoint raiz para verificar se a API está no ar."""
    return {"message": "Bem-vindo à API de Lista de Tarefas!"}

@app.get("/tasks", response_model=List[Task], tags=["Tasks"])
def get_tasks():
    """Retorna a lista de todas as tarefas."""
    return db["tasks"]

@app.get("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def get_task(task_id: int):
    """Retorna uma única tarefa pelo seu ID."""
    for task in db["tasks"]:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.post("/tasks", response_model=Task, status_code=201, tags=["Tasks"])
def create_task(task_data: TaskCreate):
    """Cria uma nova tarefa."""
    global next_task_id
    new_task = Task(
        id=next_task_id,
        name=task_data.name,
        description=task_data.description,
        completed=task_data.completed,
        priority=task_data.priority,
        due_date=task_data.due_date
    )
    db["tasks"].append(new_task)
    next_task_id += 1
    return new_task

@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
def update_task(task_id: int, task_data: TaskCreate):
    """Atualiza uma tarefa existente."""
    for i, task in enumerate(db["tasks"]):
        if task.id == task_id:
            updated_task = task.copy(update=task_data.model_dump(exclude_unset=True))
            db["tasks"][i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.patch("/tasks/{task_id}/toggle", response_model=Task, tags=["Tasks"])
def toggle_task_status(task_id: int):
    """Alterna o status 'completed' de uma tarefa."""
    for i, task in enumerate(db["tasks"]):
        if task.id == task_id:
            db["tasks"][i].completed = not db["tasks"][i].completed
            return db["tasks"][i]
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.delete("/tasks/{task_id}", response_model=dict, tags=["Tasks"])
def delete_task(task_id: int):
    """Deleta uma tarefa pelo seu ID."""
    for i, task in enumerate(db["tasks"]):
        if task.id == task_id:
            db["tasks"].pop(i)
            return {"message": "Tarefa deletada com sucesso"}
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")
