# 🔐 Cadastro e Login com PyQt5 e MySQL

App desktop em Python com telas de **cadastro** e **login**, banco MySQL e senhas protegidas por hash.

![Python](https://img.shields.io/badge/Python-3-blue)
![PyQt5](https://img.shields.io/badge/PyQt5-interface-green)
![MySQL](https://img.shields.io/badge/MySQL-banco-orange)

## ✨ Funcionalidades

- Cadastro de usuários com validação dos campos
- Login com verificação da senha
- Navegação entre as telas (principal, login e cadastro)
- Mensagens de resultado exibidas na própria tela

**Regras de cadastro:** o usuário só pode ter letras e a senha precisa ter mais de 6 caracteres.

## 🛠️ Tecnologias

Python · PyQt5 · Qt Designer · MySQL · mysql-connector-python · bcrypt · python-dotenv

## 🔒 Segurança

- Senhas salvas apenas como **hash bcrypt**, nunca em texto puro
- Consultas SQL **parametrizadas**, contra SQL injection
- Credenciais do banco no `.env`, fora do repositório
- Mensagem de login genérica: não revela se o usuário existe
- Coluna `usuario` com `UNIQUE`, para impedir nomes repetidos

## 🚀 Como rodar

**1. Clone e instale as dependências**

```bash
git clone URL_DO_REPOSITORIO
cd ProjetoBD
python -m pip install PyQt5 mysql-connector-python python-dotenv bcrypt
```

**2. Crie o banco**

Abra o `schema.sql` no MySQL Workbench e execute. Ele cria o banco `usuarios` e a tabela `usuarios_criados` (`id`, `usuario`, `senha`).

**3. Configure o `.env`**

Copie o `.env.example` para `.env` e preencha:

```
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_DATABASE=usuarios
```

**4. Execute**

```bash
python main.py
```

## 📁 Estrutura

```
ProjetoBD/
├── main.py
├── banco.py
├── schema.sql
├── application_main.py
├── application_cadastro.py
├── application_login.py
├── .env.example
└── .gitignore
```

- `main.py`: telas e ligação dos botões
- `banco.py`: conexão, hash, cadastro e login
- `application_*.py`: telas geradas pelo Qt Designer (não editar à mão)

## 📝 Observações

- O conector usa `use_pure=True`: no Windows, a extensão em C do `mysql-connector-python` causou `access violation` junto com o PyQt5.
- Projeto de estudo. Para uso real, valeria incluir limite de tentativas de login e uma API entre a tela e o banco.
