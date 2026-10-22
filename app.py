import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from application import Ui_MainWindow

class Janela (QMainWindow):
    def __init__ (self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.titulo = "Janela Principal"
        self.carregar_janela()


    def carregar_janela(self):
        self.setWindowTitle(self.titulo)
        self.show()

    def botao_cadastrar(self):
        self.
    
    
app = QApplication(sys.argv)
j = Janela()
sys.exit(app.exec_())



