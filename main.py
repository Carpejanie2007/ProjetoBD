import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout, QPushButton, QLabel
from applications.application_main import Ui_MainWindow
from applications.application_cadastro import Ui_Cadastro
from applications.application_login import Ui_Login
from banco import verificar_login,salvar_usuario, verificacao_campos


    
class Janela(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.titulo = "Janela Principal"
        self.carregar_janela()
        self.ui.botao_cadastro.clicked.connect(self.cadastro)
        self.ui.botao_login.clicked.connect(self.login)

    def carregar_janela(self):
        self.setWindowTitle(self.titulo)
        self.show()

    def cadastro(self):
        self.tela_cadastro = TelaCadastro(self)
        self.tela_cadastro.show()
        self.hide() 

    def login(self):
        self.tela_login = TelaLogin(self)
        self.tela_login.show()
        self.hide()
  

class TelaCadastro(QMainWindow):
    def __init__(self, janela_principal): 
        super().__init__()

        self.ui_cadastro = Ui_Cadastro()
        self.ui_cadastro.setupUi(self)
        self.janela_principal = janela_principal 
        self.ui_cadastro.voltar_cadastro.clicked.connect(self.botao_voltar)
        self.ui_cadastro.botao_cadastrar.clicked.connect(self.botao_enviar)

    def botao_voltar(self):
        self.janela_principal.show() 
        self.close() 

    def botao_enviar(self):
        nome_inserido_cadastro = self.ui_cadastro.nome_cadastro_input.text()
        senha_inserida_cadastro = self.ui_cadastro.senha_cadastro_input.text()

        if not verificacao_campos(nome_inserido_cadastro, senha_inserida_cadastro):
            self.ui_cadastro.label_resultado.setText("O campo nome deve ser somente letras e a senha deve ter mais de 6 caracteres!")
            return False
        
        try:
            salvamento = salvar_usuario(nome_inserido_cadastro, senha_inserida_cadastro)
            if salvamento:
                self.ui_cadastro.label_resultado.setText("Usuário cadastrado com sucesso!")
            else:
                self.ui_cadastro.label_resultado.setText("Falha ao cadastrar usuário! Esse usuário ja existe!")
        except Exception as e:
            print(e)



class TelaLogin(QMainWindow):
    def __init__(self, janela_principal):
        super().__init__()

        self.ui_login = Ui_Login()
        self.ui_login.setupUi(self)
        self.janela_principal = janela_principal
        self.ui_login.voltar.clicked.connect(self.botao_voltar)
        self.ui_login.entrar.clicked.connect(self.botao_enviar)

    def botao_voltar(self):
        self.janela_principal.show()
        self.close() 

    def botao_enviar(self):
        try:
            nome_inserido = self.ui_login.input_login_nome.text()
            senha_inserido = self.ui_login.input_login_senha.text()
            verificar = verificar_login(nome_inserido,senha_inserido)
            if verificar:
                self.ui_login.label_resultado.setText("Usuário logado com sucesso!")
            else:
                self.ui_login.label_resultado.setText("Falha ao logar usuário!")
        except Exception as e:
            print(e)


            

app = QApplication(sys.argv)
j = Janela()
sys.exit(app.exec_())
