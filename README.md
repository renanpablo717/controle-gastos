# 💰 API de Controle de Gastos Pessoais

Aplicação fullstack para cadastro e acompanhamento de gastos pessoais, com API RESTful, persistência em banco relacional e interface web simples.

## 🚀 Tecnologias

- **Backend:** Python 3 + [FastAPI](https://fastapi.tiangolo.com/)
- **Banco de dados:** PostgreSQL
- **ORM:** SQLAlchemy
- **Validação de dados:** Pydantic
- **Front-end:** HTML, CSS, [Bootstrap 5](https://getbootstrap.com/) e JavaScript puro (Vanilla JS)
- **Servidor:** Uvicorn

## 📁 Estrutura do projeto

```
controle-gastos/
├── app/
│   ├── main.py            # ponto de entrada da aplicação
│   ├── database.py        # configuração de conexão com o PostgreSQL
│   ├── models.py          # modelos das tabelas (SQLAlchemy)
│   ├── schemas.py         # schemas de validação (Pydantic)
│   ├── crud.py             # funções de acesso ao banco de dados
│   └── routers/
│       └── gastos.py       # rotas da API relacionadas a gastos
├── index.html              # interface web para consumo da API
├── .env                     # variáveis de ambiente (não versionado)
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Funcionalidades

- [x] Cadastrar novo gasto (descrição, valor, categoria e data)
- [x] Listar todos os gastos cadastrados
- [x] Filtrar gastos por categoria
- [x] Buscar um gasto específico por ID
- [x] Atualizar um gasto existente (via API e via interface web)
- [x] Remover um gasto (via API e via interface web)
- [x] Interface web com atualização automática da lista após cada ação
- [x] Interface web com mensagens de sucesso e erro para cadastro, atualização e exclusão
- [x] Interface responsiva com resumo dos gastos e filtro por categoria
- [x] Documentação automática da API via Swagger UI

## 🔧 Como executar o projeto

### Pré-requisitos

- Python 3.10 ou superior
- PostgreSQL instalado e em execução

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd controle-gastos
```

### 2. Crie e ative o ambiente virtual

**Windows (PowerShell):**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados

Crie um banco no PostgreSQL:

```sql
CREATE DATABASE controle_gastos;
```

Crie um arquivo `.env` na raiz do projeto com a string de conexão:

```
DATABASE_URL=postgresql://usuario:senha@localhost:5432/controle_gastos
```

### 5. Execute a aplicação

```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`.

O arquivo `.env` define o PostgreSQL usado pela API através da variável `DATABASE_URL`. Com a configuração local de exemplo acima, os gastos serão gravados no banco `controle_gastos` da instância local do PostgreSQL.

### 6. Acesse a documentação interativa

```
http://localhost:8000/docs
```

### 7. Acesse a interface web

Com a API em execução, abra o arquivo `index.html` na raiz do projeto diretamente no navegador. A interface usa Bootstrap 5 via CDN, então é necessária conexão à internet para carregar os estilos. Atualmente, ela envia as requisições para `http://127.0.0.1:8000/gastos/`; portanto, usa a API local e o banco configurado no `.env`, não um servidor externo. Para usar outra instalação da API, atualize a constante `API_URL` no arquivo `index.html` para o endereço dessa API.

Como o `index.html` está na raiz, ele também pode ser usado como página inicial do GitHub Pages quando a publicação estiver configurada para a raiz do repositório. A interface será exibida online, mas as operações de dados dependem de uma API acessível pelo navegador; o endereço local atual não serve aos visitantes do site.

Após cadastrar um gasto, a interface mostra “Gasto incluído com sucesso.” quando a API confirma a operação. Também informa o resultado de atualizações e exclusões e exibe mensagens de erro caso uma requisição falhe.

## 📡 Endpoints da API

| Método | Rota                              | Descrição                                   |
|--------|------------------------------------|-----------------------------------------------|
| POST   | `/gastos`                          | Cria um novo gasto                            |
| GET    | `/gastos`                          | Lista todos os gastos                         |
| GET    | `/gastos?categoria={categoria}`    | Lista gastos filtrados por categoria          |
| GET    | `/gastos/{id}`                     | Busca um gasto específico                     |
| PUT    | `/gastos/{id}`                     | Atualiza um gasto existente                   |
| DELETE | `/gastos/{id}`                     | Remove um gasto                               |

Categorias disponíveis: `CASA`, `ALIMENTACAO`, `TRANSPORTE`, `LAZER`, `SAUDE`, `OUTROS`

### Exemplo de payload (POST/PUT)

```json
{
  "descricao": "Compra no mercado",
  "valor": 200.00,
  "categoria": "CASA",
  "data": "2026-07-11"
}
```

## 🗺️ Próximos passos

- [ ] Filtro de gastos por período (data inicial/final)
- [ ] Endpoint de resumo (total por categoria/mês)
- [ ] Autenticação de usuários (JWT)
- [ ] Consumo de API externa (cotação de moedas)
- [ ] Testes automatizados (pytest)
- [ ] Deploy em EC2 (AWS) com Nginx e systemd
- [ ] CI/CD com GitHub Actions (após ter testes automatizados)

## 👤 Renan Costa

Desenvolvido como projeto de estudo, aplicando conceitos de API REST, banco de dados relacional e integração fullstack.
