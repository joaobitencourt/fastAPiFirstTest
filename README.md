## SOBRE O FAST API
- o que são type hits padrões do pyhton(pyDentic e tipagem de dados)
O FastAPI utiliza type hints padrão do Python, incluindo suporte a bibliotecas como Pydantic para validação de dados e tipagem estruturada. Por padrão, o FastAPI aproveita esses sistemas de tipagem para fornecer documentação automática e validação de dados?

Em termos de desempenho, o FastAPI é comparável a aplicações desenvolvidas em Golang e Node.js, demonstrando excelente performance em benchmarks. Essa eficiência é possível porque o framework é construído sobre o microframework Starlette e utiliza o Uvicorn como servidor, que é capaz de executar código assíncrono.

O FastAPI opera com base em um event loop implementado pelo uvLoop, que por sua vez utiliza a biblioteca libuv escrita em C. Essa arquitetura permite o processamento assíncrono eficiente, tornando o framework ideal para operações de I/O e requisições concorrentes.

- As rotas são como views já dentro dos controllers, parecido com o express do NodeJs

-  O SQL alchemy é como se fosse um JPA e hibernate pois é um sql toolkit junto com o ORM 


# INSTALAÇÃO 
 `pip install "fastapi[standard]"`
 
# INSTALAÇÃO ORM
`pip install sqlalchemy`


___
# Run Project

`fastapi dev .\fast_car_api\app.py`
