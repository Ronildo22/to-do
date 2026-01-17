## Todo Backend

Aplicação Flask simples para gerenciamento de tarefas em três colunas fixas:
`Não Iniciado`, `Fazendo` e `Concluido`.

### Executar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
flask --app src.app run
```

### Endpoints

- `POST /createTask` cria uma tarefa nova na coluna `Não Iniciado`.
  - Requisição:
    ```json
    {
      "taskName": "Criar API",
      "describeTask": "Implementar o endpoint de criação"
    }
    ```
  - Resposta 201:
    ```json
    {
      "status": "success",
      "message": "The task created in Não Iniciado column"
    }
    ```

- `GET /listColumn` lista todas as tarefas de uma coluna.
  - Requisição: `GET /listColumn?columnName=Não+Iniciado`
  - Resposta 200:
    ```json
    {
      "columnName": "Não Iniciado",
      "tasks": [
        {
          "taskName": "Criar API",
          "describeTask": "Implementar o endpoint de criação"
        }
      ]
    }
    ```

- `PUT /moveColumn` move uma tarefa entre colunas.
  - Requisição:
    ```json
    {
      "Currentcolumn": "Não Iniciado",
      "taskName": "Criar API",
      "targetColumn": "Fazendo"
    }
    ```
  - Resposta 200:
    ```json
    {
      "status": "success",
      "message": "Task moved from Não Iniciado to Fazendo"
    }
    ```

Em erros de validação ou exceções, o retorno segue o formato:

```json
{
  "status": "error",
  "message": "{Exception Error}"
}
```
