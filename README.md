Sistema de Cadastro e Login com PyQt5 e MySQL

Aplicação desktop em Python com interface gráfica (PyQt5) que permite cadastrar usuários e fazer login, guardando os dados em um banco MySQL. Projeto de estudo focado em orientação a objetos, integração com banco de dados e boas práticas de segurança.

Funcionalidades
Tela principal com navegação para Login e Cadastro
Cadastro de usuários com validação dos campos
Login com verificação da senha
Mensagens de resultado exibidas na própria tela
Botão de voltar entre as telas
Tecnologias
Python 3
PyQt5 e Qt Designer (interface)
MySQL e MySQL Workbench (banco de dados)
mysql-connector-python (conexão com o banco)
bcrypt (hash de senhas)
python-dotenv (variáveis de ambiente)
Segurança
Senhas nunca são salvas em texto puro. Elas passam por um hash com bcrypt (com salt automático e custo 12) antes de ir para o banco.
Consultas parametrizadas (%s) em todos os comandos SQL, o que evita SQL injection.
Credenciais do banco ficam no .env, que está no .gitignore e não vai para o repositório.
Mensagem de login genérica: usuário inexistente e senha errada mostram a mesma resposta, para não revelar quais usuários existem.
A coluna usuario é UNIQUE, então o próprio banco impede nomes repetidos.
Regras de cadastro
O usuário deve conter apenas letras.
A senha deve ter mais de 6 caracteres.
Estrutura do projeto
ProjetoBD/
├── main.py                  # Telas (Janela, TelaCadastro, TelaLogin) e ligação dos botões
├── banco.py                 # Conexão com o MySQL, hash, cadastro e login
├── schema.sql               # Estrutura do banco (database e tabela)
├── application_main.py      # Tela principal (gerado pelo Qt Designer)
├── application_cadastro.py  # Tela de cadastro (gerado pelo Qt Designer)
├── application_login.py     # Tela de login (gerado pelo Qt Designer)
├── .env.example             # Modelo das variáveis de ambiente
└── .gitignore

Os arquivos application_*.py são gerados a partir dos arquivos .ui do Qt Designer com o pyuic5 e não devem ser editados à mão. Toda a lógica fica em main.py e banco.py, o que separa a aparência da tela do comportamento do programa.

Como executar
1. Clonar o repositório
bash
git clone URL_DO_REPOSITORIO
cd ProjetoBD
2. Instalar as dependências
bash
python -m pip install PyQt5 mysql-connector-python python-dotenv bcrypt
3. Criar o banco de dados

Abra o schema.sql no MySQL Workbench e execute o script. Ele cria o banco usuarios e a tabela usuarios_criados:

Coluna	Tipo	Restrições
id	INT	PRIMARY KEY, AUTO_INCREMENT
usuario	VARCHAR(20)	NOT NULL, UNIQUE
senha	VARCHAR(250)	NOT NULL (guarda o hash)
4. Configurar o .env

Copie o .env.example para .env e preencha com os dados do seu MySQL:

DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_DATABASE=usuarios

O valor de DB_DATABASE deve ser igual ao nome do banco criado pelo schema.sql.

5. Rodar a aplicação
bash
python main.py
Como funciona
Cadastro: o main.py lê os campos e valida o formato. Se estiver válido, o banco.py gera o hash da senha com bcrypt e grava o usuário. Se o nome já existir, o banco recusa e a tela avisa.
Login: o banco.py busca o hash do usuário e usa bcrypt.checkpw para comparar com a senha digitada. A senha original nunca é recuperada, apenas verificada.
Telas: cada tela é uma classe que herda de QMainWindow e usa a interface gerada pelo Qt Designer. A tela principal esconde a si mesma ao abrir outra e é reexibida quando o usuário volta.
Observações
O conector é usado com use_pure=True (versão 100% Python). No Windows, a extensão em C do mysql-connector-python causou falha de acesso à memória (access violation) ao ser combinada com o PyQt5.
Este é um projeto de estudo. Para uso real, valeria adicionar bloqueio de tentativas de login, sessão de usuário e uma camada de API entre a interface e o banco.
Possíveis melhorias
Limpar os campos após o cadastro
Mensagem específica quando o usuário já existe
Mostrar uma tela de boas-vindas após o login
Testes automatizados para as funções do banco.py
