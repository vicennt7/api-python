# API com FastAPI

Projeto simples de API REST usando FastAPI para gerenciamento de tarefas.

## Requisitos

- Python 3.10+

## Instalacao

```bash
python3 -m venv .venv
pip install -r requirements.txt
```

Ative o ambiente virtual conforme o shell:

- `bash`/`zsh`: `source .venv/bin/activate`
- `fish`: `source .venv/bin/activate.fish`

## Execucao

```bash
uvicorn main:app --reload
```

API disponivel em:

- http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Endpoints

- `GET /` - healthcheck
- `GET /tasks` - lista tarefas
- `GET /tasks/{task_id}` - busca uma tarefa
- `POST /tasks` - cria tarefa
- `PUT /tasks/{task_id}` - atualiza tarefa
- `DELETE /tasks/{task_id}` - remove tarefa

## Exemplo de criacao

```bash
curl -X POST "http://127.0.0.1:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title":"Estudar FastAPI","done":false}'
```
