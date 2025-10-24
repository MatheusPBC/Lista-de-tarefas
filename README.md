# CRUD de Tarefas Moderno

Uma aplicação de lista de tarefas (To-Do List) com design moderno, construída com um backend em Python (FastAPI) e um frontend em HTML, CSS e JavaScript puro.

## Funcionalidades

- **Landing Page:** Uma página de entrada com design moderno.
- **CRUD Completo:** Crie, leia, atualize e delete tarefas.
- **Marcar como Concluída:** Alterne o status de uma tarefa entre pendente e concluída com um clique.
- **Edição no Local:** Clique no nome ou na descrição de uma tarefa para editá-la diretamente na lista, sem a necessidade de um formulário separado.
- **Prioridades:** Defina a prioridade de cada tarefa (Alta, Média, Baixa), indicada por etiquetas coloridas.
- **Datas de Vencimento:** Associe uma data de vencimento a cada tarefa. Tarefas atrasadas e não concluídas são destacadas visualmente.
- **Filtros:** Filtre a visualização de tarefas por "Todas", "Ativas" e "Concluídas".
- **Busca em Tempo Real:** Pesquise tarefas pelo nome ou descrição com atualização instantânea da lista.
- **Arrastar e Soltar:** Reordene as tarefas na interface de forma visual, arrastando-as para a posição desejada (a ordem não é persistida no backend).
- **Design Moderno:** Interface com "glassmorphism", gradientes e animações sutis para uma experiência de usuário agradável.

## Tecnologias Utilizadas

### Backend
- **Python 3**
- **FastAPI:** Framework web para a criação da API.
- **Uvicorn:** Servidor ASGI para rodar a aplicação FastAPI.

### Frontend
- **HTML5**
- **CSS3:** Utilizando Flexbox, Grid e Variáveis CSS para um design responsivo e moderno.
- **JavaScript (ES6+):** JavaScript puro para toda a interatividade do frontend.
- **SortableJS:** Biblioteca leve para a funcionalidade de arrastar e soltar.

## Como Executar o Projeto

Siga os passos abaixo para configurar e rodar a aplicação em sua máquina local.

### Pré-requisitos

- Python 3.7 ou superior instalado.
- `pip` (gerenciador de pacotes do Python).

### 1. Configuração do Backend

Primeiro, configure e inicie o servidor da API.

```bash
# 1. Navegue até a pasta do backend
cd backend

# 2. (Opcional, mas recomendado) Crie e ative um ambiente virtual
# Em Windows
python -m venv .venv
.venv\Scripts\activate
# Em macOS/Linux
source .venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Inicie o servidor
uvicorn main:app --reload
```

O servidor do backend estará rodando em `http://localhost:8000`.

### 2. Utilização do Frontend

Com o backend rodando, basta abrir os arquivos HTML no seu navegador.

1.  Abra o arquivo `frontend/index.html` no seu navegador para ver a landing page.
2.  Clique no botão **"Acessar o CRUD"** para ser direcionado à aplicação da lista de tarefas (`crud.html`).

E pronto! A aplicação estará pronta para uso.
