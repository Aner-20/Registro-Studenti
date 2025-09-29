import sys, json, subprocess
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from MenuPage import MenuPage

FILE_NAME = "admin.json"

class LoginPage(QMainWindow):
    def __init__(self):
        super().__init__()
        self.admin = {}
        
        self.setGeometry(700,300,400,400)
        self.setWindowTitle("Login page")
        self.load_credentials()
        self.center_window()
        self.initUI()
        
    def initUI(self):
        central_widget = QWidget()
        central_widget.setStyleSheet(f"""
           QWidget {{
               background-color: #c1121f;
               color:  #f8f9fa;
           }}
           
           QLineEdit{{
               background-color: #000;
               padding: 10px 5px;
               border-radius: 10px;
               border: 2px solid #f8f9fa;
               
           }} 
           QPushButton{{
               padding: 10px 5px;
               border-radius: 10px;
               background-color: #000;
               border: 2px solid #f8f9fa;
           }}   
           
                    
                                     
        """)
        
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        form_layout = QVBoxLayout()
        form_layout.setSpacing(30)
        
        font = QFont("Arial", 20)
        
        self.username_label = QLabel("Username")
        self.username_label.setFont(font)
        
        self.username_entry_box = QLineEdit()
        self.username_entry_box.setFont(font)
        self.username_entry_box.setFixedWidth(250)
        
        self.password_label = QLabel("Password")
        self.password_label.setFont(font)
        
        self.password_entry_box = QLineEdit()
        self.password_entry_box.setFont(font)
        self.password_entry_box.setEchoMode(QLineEdit.Password) 
        self.password_entry_box.setFixedWidth(250)
        
        self.btn = QPushButton("Login")
        self.btn.setFont(font)
        self.btn.clicked.connect(self.on_click)
        self.btn.setFixedWidth(150)
        
        form_layout.addWidget(self.username_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.username_entry_box, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.password_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.password_entry_box, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.btn, alignment=Qt.AlignCenter)
        
        # Spacer per centrare verticalmente
        main_layout.addStretch()
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        
        central_widget.setLayout(main_layout)
        
    def on_click(self):
        username = self.username_entry_box.text().strip()
        password = self.password_entry_box.text().strip() 


        if username == self.admin["admin"] and password == self.admin["password"]:
           QMessageBox.information(self, "Accesso", "Accesso concesso!")
           self.close()
           subprocess.Popen([sys.executable, "MenuPage.py", "--from-login"])
           
           
           
        elif username != self.admin["admin"] or password != self.admin["password"]:
            QMessageBox.warning(None, "Attenzione", "Username errato o password errata")
        
        elif username == "" and password == "":
            QMessageBox.warning(None, "Attenzione", "Non hai inserito niente!")
            
    def load_credentials(self):
        try:
            with open(FILE_NAME, "r") as f:
                self.admin = json.load(f)
                
        except FileNotFoundError:
            pass 
    
    def center_window(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        x = (screen_geometry.width() - self.width()) // 2
        y = (screen_geometry.height() - self.height()) // 2
        self.move(x, y)
    
def main():
    app = QApplication(sys.argv)
    window = LoginPage()
    window.show()
    sys.exit(app.exec_()) 
    
if __name__ == '__main__':
    main()

