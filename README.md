# API Raízes do Nordeste

## 1. Descrição do projeto

A API Raízes do Nordeste é uma aplicação back-end desenvolvida como projeto acadêmico para simular a gestão operacional de uma empresa fictícia voltada à comercialização de produtos regionais nordestinos.

A aplicação permite o cadastro de usuários, unidades, produtos, controle de estoque, criação de pedidos, simulação de pagamento e consulta de pedidos por canal e status.

O fluxo principal implementado é:

```text
Pedido → Pagamento mock → Atualização de status
```

A API foi desenvolvida utilizando Python, FastAPI, SQLite, SQLAlchemy e autenticação com JWT.

## Repositório do projeto

O código-fonte da API está disponível no repositório público:

https://github.com/Matthgom/api-raizes-do-nordeste

O repositório contém:

- código-fonte do back-end;
- estrutura de pastas da aplicação;
- README com instruções de execução;
- arquivo `.env.example`;
- coleção de testes Postman/Insomnia;
- evidências e documentação complementar, quando aplicável.

## 2. Tecnologias utilizadas

As principais tecnologias utilizadas no projeto são:

```text
Python
FastAPI
Uvicorn
SQLite
SQLAlchemy
Pydantic
JWT
Passlib
Bcrypt
Swagger
```

## 3. Funcionalidades implementadas

O projeto contempla as seguintes funcionalidades:

```text
Cadastro de usuários
Login de usuários
Geração de token JWT
Proteção de rotas autenticadas
Cadastro e consulta de unidades
Cadastro e consulta de produtos
Controle de estoque por produto e unidade
Criação de pedidos
Validação de estoque
Baixa automática de estoque
Pagamento mock
Atualização de status do pedido
Consulta de pedidos por canal
Consulta de pedidos por status
```

## 4. Estrutura de pastas

A estrutura principal do projeto é:

```text
api_raizes_do_nordeste/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── unidade.py
│   │   ├── produto.py
│   │   ├── estoque.py
│   │   ├── pedido.py
│   │   └── pagamento.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user_schema.py
│   │   ├── auth_schema.py
│   │   ├── unidade_schema.py
│   │   ├── produto_schema.py
│   │   ├── estoque_schema.py
│   │   ├── pedido_schema.py
│   │   └── pagamento_schema.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── user_routes.py
│   │   ├── auth_routes.py
│   │   ├── unidade_routes.py
│   │   ├── produto_routes.py
│   │   ├── estoque_routes.py
│   │   ├── pedido_routes.py
│   │   └── pagamento_routes.py
│   │
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── pedido_service.py
│       └── pagamento_service.py
│
├── requirements.txt
├── README.md
└── raizes.db
```

## 5. Pré-requisitos

Para executar o projeto, é necessário ter o Python instalado na máquina.

Versão utilizada no desenvolvimento:

```text
Python 3.13.1
```

## 6. Como executar o projeto

### 6.1 Acessar a pasta do projeto

No terminal, acesse a pasta onde o projeto está salvo.

Exemplo:

```powershell
cd C:\Users\matth\Desktop\api_raizes_do_nordeste
```

### 6.2 Criar o ambiente virtual

Execute:

```powershell
python -m venv venv
```

### 6.3 Ativar o ambiente virtual

No Windows PowerShell, execute:

```powershell
.\venv\Scripts\Activate.ps1
```

Quando o ambiente virtual estiver ativo, o terminal exibirá:

```text
(venv)
```

### 6.4 Instalar as dependências

Com o ambiente virtual ativo, execute:

```powershell
pip install -r requirements.txt
```

O arquivo requirements.txt deve conter:

```text
fastapi
uvicorn
sqlalchemy
python-jose
passlib
bcrypt
python-multipart
email-validator
```

### 6.5 Executar a API

Para iniciar a aplicação, execute:

```powershell
uvicorn app.main:app --reload
```

Se a aplicação iniciar corretamente, será exibida uma mensagem indicando que o servidor está rodando em:

```text
http://127.0.0.1:8000
```

## 7. Como acessar a API

Após iniciar a aplicação, acesse no navegador:

```text
http://127.0.0.1:8000
```

A resposta esperada é:

```json
{
  "mensagem": "API Raízes do Nordeste está funcionando!"
}
```

## 8. Documentação Swagger

A documentação automática da API pode ser acessada em:

```text
http://127.0.0.1:8000/docs
```

Por meio do Swagger, é possível testar todos os endpoints da aplicação.

## 9. Autenticação

A API utiliza autenticação com JWT.

Para acessar rotas protegidas, é necessário realizar login no Swagger por meio do botão Authorize.

Dados de teste utilizados:

```text
username: admin@email.com
password: 123456
```

O campo username representa o e-mail do usuário cadastrado.

Após a autenticação, o Swagger envia automaticamente o token JWT nas requisições protegidas.

## 10. Fluxo recomendado de teste

Para testar a API corretamente, recomenda-se seguir a ordem abaixo:

```text
1. Cadastrar usuário
2. Realizar login
3. Autorizar no Swagger
4. Cadastrar unidade
5. Cadastrar produto
6. Cadastrar estoque
7. Criar pedido
8. Simular pagamento mock
9. Consultar pedido atualizado
10. Consultar pedidos por canal ou status
```

## 11. Exemplos de uso

### 11.1 Cadastro de usuário

Endpoint:

```text
POST /usuarios/
```

Exemplo de requisição:

```json
{
  "nome": "Administrador",
  "email": "admin@email.com",
  "senha": "123456",
  "perfil": "admin"
}
```

Resultado esperado:

```text
201 Created
```

### 11.2 Login

Endpoint:

```text
POST /auth/login
```

Dados utilizados no Swagger:

```text
username: admin@email.com
password: 123456
```

Resultado esperado:

```json
{
  "access_token": "token_jwt_gerado",
  "token_type": "bearer"
}
```

### 11.3 Cadastro de unidade

Endpoint:

```text
POST /unidades/
```

Exemplo de requisição:

```json
{
  "nome": "Unidade Recife",
  "cidade": "Recife",
  "estado": "PE",
  "canal": "loja_fisica"
}
```

Resultado esperado:

```text
201 Created
```

### 11.4 Cadastro de produto

Endpoint:

```text
POST /produtos/
```

Exemplo de requisição:

```json
{
  "nome": "Rapadura",
  "descricao": "Rapadura tradicional nordestina",
  "categoria": "Doces",
  "preco": 8.5
}
```

Resultado esperado:

```text
201 Created
```

### 11.5 Cadastro de estoque

Endpoint:

```text
POST /estoques/
```

Exemplo de requisição:

```json
{
  "produto_id": 1,
  "unidade_id": 1,
  "quantidade": 50
}
```

Resultado esperado:

```text
201 Created
```

### 11.6 Criação de pedido

Endpoint:

```text
POST /pedidos/
```

Exemplo de requisição:

```json
{
  "unidade_id": 1,
  "cliente_nome": "Cliente Teste",
  "canal": "loja_fisica",
  "itens": [
    {
      "produto_id": 1,
      "quantidade": 2
    }
  ]
}
```

Resultado esperado:

```json
{
  "id": 1,
  "usuario_id": 1,
  "unidade_id": 1,
  "cliente_nome": "Cliente Teste",
  "canal": "loja_fisica",
  "status": "pendente_pagamento",
  "valor_total": 17.0
}
```

Após a criação do pedido, o estoque é reduzido automaticamente.

Exemplo:

```text
Estoque inicial: 50
Quantidade comprada: 2
Estoque final: 48
```

### 11.7 Pagamento mock

Endpoint:

```text
POST /pagamentos/mock
```

Exemplo de requisição:

```json
{
  "pedido_id": 1,
  "metodo": "pix",
  "aprovado": true
}
```

Resultado esperado:

```json
{
  "id": 1,
  "pedido_id": 1,
  "metodo": "pix",
  "status": "aprovado",
  "valor": 17.0
}
```

Após o pagamento aprovado, o pedido é atualizado para:

```text
pago
```

### 11.8 Consulta do pedido

Endpoint:

```text
GET /pedidos/1
```

Resultado esperado:

```text
status: pago
```

### 11.9 Consulta de pedidos por canal

Endpoint:

```text
GET /pedidos/?canal=loja_fisica
```

Resultado esperado:

```text
200 OK
```

### 11.10 Consulta de pedidos por status

Endpoint:

```text
GET /pedidos/?status_pedido=pago
```

Resultado esperado:

```text
200 OK
```

## 12. Principais endpoints

| Método | Endpoint         | Descrição                                               |
| ------ | ---------------- | ------------------------------------------------------- |
| GET    | /                | Verifica se a API está funcionando.                     |
| POST   | /usuarios/       | Cadastra um novo usuário.                               |
| GET    | /usuarios/       | Lista usuários cadastrados.                             |
| POST   | /auth/login      | Realiza login e gera token JWT.                         |
| GET    | /auth/me         | Retorna o usuário autenticado.                          |
| POST   | /unidades/       | Cadastra uma unidade.                                   |
| GET    | /unidades/       | Lista unidades cadastradas.                             |
| GET    | /unidades/{id}   | Consulta uma unidade específica.                        |
| PUT    | /unidades/{id}   | Atualiza uma unidade.                                   |
| POST   | /produtos/       | Cadastra um produto.                                    |
| GET    | /produtos/       | Lista produtos cadastrados.                             |
| GET    | /produtos/{id}   | Consulta um produto específico.                         |
| PUT    | /produtos/{id}   | Atualiza um produto.                                    |
| POST   | /estoques/       | Cadastra estoque para produto e unidade.                |
| GET    | /estoques/       | Lista registros de estoque.                             |
| GET    | /estoques/{id}   | Consulta um estoque específico.                         |
| PUT    | /estoques/{id}   | Atualiza quantidade em estoque.                         |
| POST   | /pedidos/        | Cria um pedido.                                         |
| GET    | /pedidos/        | Lista pedidos com filtros opcionais por canal e status. |
| GET    | /pedidos/{id}    | Consulta um pedido específico.                          |
| POST   | /pagamentos/mock | Simula o pagamento de um pedido.                        |
| GET    | /pagamentos/     | Lista pagamentos registrados.                           |
| GET    | /pagamentos/{id} | Consulta um pagamento específico.                       |

## 13. Regras de negócio implementadas

As principais regras de negócio implementadas foram:

```text
E-mail de usuário deve ser único.
Senha deve ser armazenada com hash.
Produto deve possuir preço maior que zero.
Estoque não pode ser negativo.
Pedido deve possuir ao menos um item.
Pedido deve estar vinculado a uma unidade.
Pedido deve possuir canal de venda.
Produto vendido deve existir no sistema.
Quantidade solicitada deve ser maior que zero.
Pedido só pode ser criado com estoque suficiente.
Estoque deve ser reduzido após criação do pedido.
Pedido deve iniciar com status pendente_pagamento.
Pagamento mock só pode ser feito para pedido existente.
Pagamento aprovado atualiza o pedido para pago.
Pagamento recusado atualiza o pedido para pagamento_recusado.
Pedido já pago não deve receber novo pagamento.
```

## 14. Testes realizados

Os testes foram realizados manualmente pelo Swagger.

Principais validações:

```text
Cadastro de usuário
Login com JWT
Rota protegida sem autenticação
Cadastro de unidade
Cadastro de produto
Cadastro de estoque
Criação de pedido
Baixa automática de estoque
Pagamento mock aprovado
Atualização do status do pedido
Tentativa de pagamento duplicado
Produto com preço inválido
Estoque com quantidade negativa
Pedido com estoque insuficiente
Consulta por canal
Consulta por status
```

## 15. Observações importantes

O banco SQLite é criado localmente no arquivo:

```text
raizes.db
```

Caso o arquivo seja apagado, ele será recriado automaticamente ao iniciar a API, porém os dados cadastrados anteriormente serão perdidos.

O projeto não possui interface gráfica própria. Os testes são realizados pelo Swagger.

A integração de pagamento é mockada, ou seja, simulada internamente pela API. Não há integração real com Pix, cartão, boleto ou gateway externo.

## 16. Melhorias futuras

Funcionalidades sugeridas para versões futuras:

```text
Cadastro completo de clientes
Programa de fidelização
Campanhas promocionais
Relatórios gerenciais
Dashboard
Integração real com meios de pagamento
Controle avançado de permissões por perfil
Histórico de movimentações de estoque
Cancelamento de pedidos
Notificações
Integração com front-end
```

## 17. Status do projeto

Status atual:

```text
Projeto funcional
API executando localmente
Swagger disponível
Autenticação JWT implementada
Banco SQLite funcionando
Fluxo principal validado
Testes manuais realizados
```

Fluxo principal validado:

```text
Pedido → Pagamento mock → Atualização de status
```
