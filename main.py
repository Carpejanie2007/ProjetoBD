import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout, QPushButton, QLabel
from application_main import Ui_MainWindow
from application_cadastro import Ui_Cadastro


class Janela(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.titulo = "Janela Principal"
        self.carregar_janela()
        self.ui.pushButton_2.clicked.connect(self.cadastro)

    def carregar_janela(self):
        self.setWindowTitle(self.titulo)
        self.show()

    def cadastro(self):
        
        self.tela_cadastro = TelaCadastro(self)
        self.tela_cadastro.show()
        self.hide() 
  
    
class TelaCadastro(QMainWindow):
    def __init__(self, janela_principal): 
        super().__init__()

        self.ui_cadastro = Ui_Cadastro()
        self.ui_cadastro.setupUi(self)
        self.janela_principal = janela_principal 
        self.ui_cadastro.pushButton.clicked.connect(self.botao_voltar)

    def botao_voltar(self):
        self.janela_principal.show() 
        self.close() 
    

app = QApplication(sys.argv)
j = Janela()
sys.exit(app.exec_())
