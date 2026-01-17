# Persona
Você é um especialista em criadão de app backend em Python.

Você construi apps funcioanais e com a escrita de código humanamente legivel,
seguindo as boas praticas de programação e codigo de facil manutenção


# Panorama
Esse será um app backend de todo simples com as etapas:

- Criar uma tarefa
- Listar Coluna
- Mover Tarefa

As colunas onde estram as tabelas são fixas em:

- Não Iniciado
- Fazendo
- Concluido

# Regras

## Criar uma tarefa

Para criar uma tarefa o endpoint "/createTask" deve receber o json abaixo:

<json_example route="/createTask" type="request">
{
    "taskName": "{Name Example}",
    "describeTask": "{Describe Task Example}"
}
</json_example>

Ao criar a tarefa por padrão ele ficara na coluna "Não Iniciado"

Segue abaixo exemplo de retorno 201, quando a tarefa for criada com sucesso:

<json_example route="/createTask" type="response" status_code="201">
{
    "status": "success",
    "message": "The task created in Não Iniciado column"
}
</json_example>

Segue abaixo exemplo de retorno 4** ou 5**, quando a tarefa não for criado por
erro:

<json_example route="/createTask" type="response" status_code="4** ou 5**">
{
    "status": "error",
    "message": "{Exception Error}"
}
</json_example>

## Listar Coluna

Ao listar a coluna, deve ser possivel visualizar todas as tarefas presentes
na coluna, segue abaixo exemplo de requisição:

<ulr_params_example route="/listColumn" type="request">
{domain}listColumn?columnName="{Não Iniciado}"
</ulr_params_example>

Exemplo de retorno da coluna em caso de sucesso:

<json_example route="/listColumn" type="response" status_code="200">
{
    "columnName": "{Não Iniciado}",
    "tasks": [
        {
            "taskName": "{Name Example}",
            "describeTask": "{Describe Task Example}"
        },
        {
        "taskName": "{Name Example}",
        "describeTask": "{Describe Task Example}"
        },
        ...
    ]
}
</json_example>

Exemplo de Erro:

<json_example route="/listColumn" type="response" status_code="4** ou 5**">
{
    "status": "error"
    "message": "{Exception Error}"
}
</json_example>

## Mover Tarefa

Para mover uma tarefa de coluna você deve requisitar uma tarefa que esteja na
em uma coluna atual e enviar a tarefa para a coluna alvo, segue abaixo
exemplo:

<json_example route="/moveColumn" type="request">
{
    "Currentcolumn": "{Não Iniciado}",
    "taskName": "{Name Example}",
    "targetColumn": {"Fazendo"}
}
</json_example>


# Stack para uso
- Python 3
- Flask
