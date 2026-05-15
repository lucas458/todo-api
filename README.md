# Task Manager API

Uma API RESTful desenvolvida com Django REST Framework (DRF) para gerenciamento de tarefas, incluindo categorização, níveis de prioridade e endpoints personalizados para tarefas atrasadas.

## Requisitos
- Python 3.x
- Django 5.x+
- Django REST Framework

## Como Rodar o Projeto

1. Acesse a pasta do projeto.
2. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install django djangorestframework
   ```
4. Execute as migrações do banco de dados:
   ```bash
   python manage.py migrate
   ```
5. Inicie o servidor de desenvolvimento:
   ```bash
   python manage.py runserver
   ```
6. Acesse a API em: `http://127.0.0.1:8000/api/`

## Endpoints Disponíveis

### Categorias (`/api/categories/`)

- `GET /api/categories/` - Lista todas as categorias.
- `POST /api/categories/` - Cria uma nova categoria.
- `GET /api/categories/{id}/` - Detalhes de uma categoria.
- `PUT/PATCH /api/categories/{id}/` - Atualiza uma categoria.
- `DELETE /api/categories/{id}/` - Deleta uma categoria.

**Exemplo de Payload JSON (POST/PUT):**
```json
{
    "name": "Trabalho"
}
```

**Exemplo de Resposta JSON:**
```json
{
    "id": 1,
    "url": "http://127.0.0.1:8000/api/categories/1/",
    "name": "Trabalho"
}
```

### Tarefas (`/api/tasks/`)

- `GET /api/tasks/` - Lista todas as tarefas.
- `POST /api/tasks/` - Cria uma nova tarefa.
- `GET /api/tasks/{id}/` - Detalhes de uma tarefa.
- `PUT/PATCH /api/tasks/{id}/` - Atualiza uma tarefa.
- `DELETE /api/tasks/{id}/` - Deleta uma tarefa.
- `GET /api/tasks/atrasadas/` - Retorna tarefas com `is_done=False` e `created_at` maior que 7 dias atrás.

**Exemplo de Payload JSON (POST/PUT):**
```json
{
    "title": "Finalizar relatório",
    "description": "Relatório mensal de vendas",
    "priority": "alta",
    "is_done": false,
    "category": 1
}
```

**Exemplo de Resposta JSON:**
```json
{
    "id": 1,
    "url": "http://127.0.0.1:8000/api/tasks/1/",
    "title": "Finalizar relatório",
    "description": "Relatório mensal de vendas",
    "priority": "alta",
    "is_done": false,
    "created_at": "2026-05-15T11:00:00Z",
    "updated_at": "2026-05-15T11:00:00Z",
    "category": 1,
    "category_name": "Trabalho"
}
```

**Regras de Negócio e Validação:**
- **Prioridade Alta**: A API não permite a criação ou atualização de uma tarefa para prioridade `'alta'` caso já existam 3 tarefas com prioridade alta não concluídas. Nessas situações a API retorna um erro `400 Bad Request` com os detalhes da falha na validação.

## Códigos de Status Retornados

- `200 OK` - Requisição processada com sucesso (GET, PUT, PATCH).
- `201 Created` - Recurso criado com sucesso (POST).
- `204 No Content` - Recurso deletado com sucesso (DELETE).
- `400 Bad Request` - Erro de validação nos dados enviados (ex: limites de prioridade alta alcançados).
- `404 Not Found` - Recurso não encontrado.
- `500 Internal Server Error` - Erro não tratado no servidor.
