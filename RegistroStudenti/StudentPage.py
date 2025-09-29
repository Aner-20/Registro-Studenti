import sys 
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QRegularExpression
from PyQt5.QtGui import QFont, QIntValidator, QRegularExpressionValidator
#from data import student_data

class StudentPage(QMainWindow):
    def __init__(self, student_data, callback=None):
        super().__init__()
        self.student_data = student_data
        self.callback = callback
        self.setGeometry(700,300,400,400)
        self.center_window()
        self.initUI()
        
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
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
        
        
        
        main_layout = QVBoxLayout()
        form_layout = QVBoxLayout()
        form_layout.setSpacing(20)

        font = QFont("Arial", 16)
        
        regex = QRegularExpression("^[a-zA-Z]*$") # accetta solo lettere
        validator_letters = QRegularExpressionValidator(regex)
        
        self.name_label = QLabel("Nome")
        self.name_label.setFont(font)
        self.name_input = QLineEdit()
        self.name_input.setFont(font)
        self.name_input.setPlaceholderText("Solo lettere")
        self.name_input.setValidator(validator_letters)
        
        self.surname_label = QLabel("Cognome")
        self.surname_label.setFont(font)
        self.surname_input = QLineEdit()
        self.surname_input.setFont(font)
        self.surname_input.setPlaceholderText("Solo lettere")
        self.surname_input.setValidator(validator_letters)

        self.subject_label = QLabel("Materia")
        self.subject_label.setFont(font)
        self.subject_input = QLineEdit()
        self.subject_input.setFont(font)
        self.subject_input.setPlaceholderText("Solo lettere")
        self.subject_input.setValidator(validator_letters)        
        
        validator_numbers = QIntValidator()
        
        self.grade_label = QLabel("Voto")
        self.grade_label.setFont(font)
        self.grade_input = QLineEdit()
        self.grade_input.setFont(font)
        self.grade_input.setPlaceholderText("Solo numeri")
        self.grade_input.setValidator(validator_numbers)
        
        self.presences_label = QLabel("Presenze")
        self.presences_label.setFont(font)
        self.presences_input = QLineEdit()
        self.presences_input.setFont(font)
        self.presences_input.setPlaceholderText("Solo numeri")
        self.presences_input.setValidator(validator_numbers)
        
        self.add_btn = QPushButton("Aggiungi")
        self.add_btn.setFont(font)
        self.add_btn.clicked.connect(self.add_student)
        
        form_layout.addWidget(self.name_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.name_input, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.surname_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.surname_input, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.grade_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.grade_input, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.subject_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.subject_input, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.presences_label, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.presences_input, alignment=Qt.AlignCenter)
        form_layout.addWidget(self.add_btn, alignment=Qt.AlignCenter)
        
        main_layout.addStretch()
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        
        central_widget.setLayout(main_layout)
        
        
    def add_student(self):   
        
        name = self.name_input.text().strip()
        surname = self.surname_input.text().strip()
        subject = self.subject_input.text().strip()
        grade = self.grade_input.text().strip()
        presences = self.presences_input.text().strip()
        
        
        if name != "" and surname != "" and subject != "" and grade != "" and presences != "":
            print("Ok")
            grade = int(grade)
            presences = int(presences)
            if grade <= 0 and grade >= 10:
                print("Insert a number between 0 and 10!")
            elif grade >= 0 and grade <= 10:
                
                new_row = {
                    "Studente": f"{name} {surname}",
                    "Materia": subject,
                    "Voto": int(grade),
                    "Presenze": int(presences)
                }
                self.student_data.loc[len(self.student_data)] = new_row # aggiunge al dataframe
                print(self.student_data)
                QMessageBox.information(self, "Successo", "Studente aggiunto!")
                
                # Salvataggio su CSV
                self.student_data.to_csv("students.csv", index=False)
                
                # Aggiorna MenuPage
                if self.callback:
                    self.callback()
                
                self.close()
            
        else:
            QMessageBox.warning(self, "Errore", "Compila tutti i campi!")
    
    def center_window(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        x = (screen_geometry.width() - self.width()) // 2
        y = (screen_geometry.height() - self.height()) // 2
        yoffset = y - 200
        self.move(x, yoffset)
    
def main():
    app = QApplication(sys.argv)
    window = StudentPage()
    window.show()
    sys.exit(app.exec_()) # exec() execute method
    
if __name__ == '__main__':
    main()

