# 🎵 Baú de Músicas

Projeto em Python que permite armazenar, listar e deletar músicas favoritas, com informações de título, artista e álbum. Utiliza FastAPI no backend, PostgreSQL via Docker, Postman para testes de API, DBeaver para visualização do banco e um front-end simples com HTML/CSS.

---

## 🚀 Tecnologias Utilizadas

- [Python 3.x](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Docker](https://www.docker.com/)
- [PostgreSQL](https://www.postgresql.org/)
- [DBeaver](https://dbeaver.io/)
- [Postman](https://www.postman.com/)
- HTML + CSS

---

## 🧱 Estrutura do Projeto

music-vault/
│
├── backend/
│ ├── app.py # Arquivo principal da API
│ ├── models.py # Modelo da tabela de músicas
│ ├── database.py # Configuração do banco
│ ├── requirements.txt # Dependências do backend
│
├── frontend/
│ ├── index.html # Página web de interface
│ └── style.css # Estilo da página
│
├── docker-compose.yml # Configuração do banco no Docker
└── README.md


---

## 🐘 Banco de Dados com Docker

### Suba o banco com o seguinte comando:

```bash
docker-compose up -d


