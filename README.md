# 🚀 Criando Uma API com FastAPI Utilizando TDD

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Pytest](https://img.shields.io/badge/tests-passing-brightgreen?logo=pytest)](https://docs.pytest.org/)
[![MongoDB](https://img.shields.io/badge/MongoDB-6.0-green?logo=mongodb)](https://www.mongodb.com/)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

Repositório com os arquivos desenvolvidos durante o projeto **"Criando Uma API com FastAPI Utilizando TDD"** da [Digital Innovation One (DIO)](https://www.dio.me/).  

---

## 📌 Descrição

Neste projeto você aprenderá na prática como implementar o **TDD (Test-Driven Development)** em uma aplicação utilizando **FastAPI** juntamente com **Pytest**.  
Criaremos juntos uma API utilizando o banco de dados **MongoDB**, realizando **testes unitários** e **de integração**.  
Além disso, o projeto traz boas práticas de como **documentar** e **estruturar** uma aplicação Python.

---

## 🛠️ Tecnologias Utilizadas

- [Python 3.10+](https://www.python.org/)  
- [FastAPI](https://fastapi.tiangolo.com/)  
- [Pytest](https://docs.pytest.org/)  
- [MongoDB](https://www.mongodb.com/)  
- [Pydantic](https://docs.pydantic.dev/)  
- [Docker](https://www.docker.com/) (opcional, para containerização do ambiente)

---

## ⚙️ Funcionalidades

- Implementação de API REST com FastAPI  
- Integração com banco de dados MongoDB  
- Criação de testes unitários e de integração com Pytest  
- Desenvolvimento guiado por testes (**TDD**)  
- Documentação automática de rotas com Swagger UI  

---

## ▶️ Como Executar o Projeto

1. **Clone o repositório**
   ```bash
   git clone https://github.com/seu-usuario/nome-do-repositorio.git
   cd nome-do-repositorio
   ```

2. **Crie e ative um ambiente virtual**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Acesse a documentação interativa**
   ```
   http://127.0.0.1:8000/docs
   ```

---

## 🧪 Executando os Testes

Para rodar os testes unitários e de integração:

```bash
pytest
```

---

## 📂 Estrutura de Pastas (exemplo)

```
📦 nome-do-repositorio
 ┣ 📂 app
 ┃ ┗ 📜 main.py
 ┣ 📂 tests
 ┃ ┗ 📜 test_app.py
 ┣ 📜 requirements.txt
 ┣ 📜 README.md
 ┣ 📜 LICENSE
 ┣ 📜 .gitignore
```

---

## 📖 Referências

- [Documentação FastAPI](https://fastapi.tiangolo.com/)  
- [Pytest](https://docs.pytest.org/en/stable/)  
- [MongoDB](https://www.mongodb.com/docs/)  
- [Digital Innovation One](https://www.dio.me/)

---

## 📝 Licença

Este projeto está licenciado sob os termos da licença **MIT**.  
Consulte o arquivo [LICENSE](LICENSE) para mais informações.  

---

👩‍💻 Desenvolvido por **Amanda do Carmo** durante o bootcamp da **Digital Innovation One**.
