import sys 
import pandas as pd
import matplotlib.pyplot as plt

from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from StudentPage import StudentPage
from data import student_data



class MenuPage(QMainWindow):
    def __init__(self):
        super().__init__()
        

        self.student_data = student_data
        
        self.setGeometry(200, 200, 1000, 700)
        self.setWindowTitle("Statistics Students")
        self.center_window()
        self.initUI()
        
    def initUI(self):
        central_widget = QWidget()
        central_widget.setStyleSheet(f"""
           QWidget {{
               background-color: #c1121f;
               color: #f8f9fa;
           }}                          
           
           QPushButton{{
               background-color: #000;
               border: 2px solid #f8f9fa;
               border-radius: 10px;
               padding: 10px 5px;
               font-size: 16px;
           }}
           QLabel{{
               font-size: 20px;
               font-family: Arial;
           }}
           QComboBox{{
               background-color: #000;
               font-size: 16px;
               min-height: 30px;
           }}
           QTableWidget{{
               background-color: #000;
               color: #f8f9fa
               selection-background-color: #c1121f;
               
           }}
                  
        """)
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        
        # Sezione filtri
        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Studente: "))
        self.student_filter = QComboBox()
        self.student_filter.currentIndexChanged.connect(self.update_table_and_plot)
        filter_layout.addWidget(self.student_filter)
        
        filter_layout.addWidget(QLabel("Materia:"))
        self.subject_filter = QComboBox()
        self.subject_filter.currentIndexChanged.connect(self.update_table_and_plot)
        filter_layout.addWidget(self.subject_filter)

        filter_layout.addWidget(QLabel("Ordina per Voto:"))
        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["Decrescente", "Crescente"])
        self.sort_combo.currentIndexChanged.connect(self.update_table_and_plot)
        filter_layout.addWidget(self.sort_combo)
        
        
        main_layout.addLayout(filter_layout)
        
        self.table = QTableWidget()
        self.table.setFixedHeight(200)
        self.table.horizontalHeader().setStyleSheet("QHeaderView::section { background-color: #000000; color: #f8f9fa; padding: 6px; }")
        self.table.verticalHeader().setStyleSheet("QHeaderView::section { background-color: #000000; color: #f8f9fa; padding: 6px; }")
        main_layout.addWidget(self.table)
        
        # Bottoni 
        button_layout = QHBoxLayout()
        self.load_btn = QPushButton("Carica csv")
        self.load_btn.setFixedWidth(300)
        self.load_btn.clicked.connect(self.load_csv)
        
        
        self.add_btn = QPushButton("Aggiungi Studente")
        self.add_btn.setFixedWidth(300)
        self.add_btn.clicked.connect(self.open_add_page)
        
        self.remove_btn = QPushButton("Rimuovi Studente")
        self.remove_btn.setFixedWidth(300)
        self.remove_btn.clicked.connect(self.remove_student)
    
        
        button_layout.addWidget(self.load_btn)
        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.remove_btn)
        main_layout.addLayout(button_layout)
        
        # Area per grafico
        # figure è il grafico, ax sono un set di assi
        # FIgureCanvas: classe di PyQt5 che serve a integrare Matplotlib nella GUI
        # Senza FigureCanvas si aprirebbe una finestra separata 
        self.figure, self.ax = plt.subplots()
        self.ax.set_facecolor("#000")
        self.ax.tick_params(axis="x", colors="#f8f9fa")
        self.ax.tick_params(axis="y", colors="#f8f9fa")
        self.figure.patch.set_facecolor("#111111")
        self.canvas = FigureCanvas(self.figure)
        main_layout.addWidget(self.canvas)
        
        central_widget.setLayout(main_layout)
        
    
    def load_csv(self):
        
        file_name, _= QFileDialog.getOpenFileName(
            self, "Seleziona un file CSV", "", "CSV FIles (*.csv)"
        )
        if file_name:
            try:
                self.student_data = pd.read_csv(file_name)
                print(self.student_data)
                if not all(col in self.student_data.columns for col in ["Studente", "Materia", "Voto", "Presenze"]):
                    QMessageBox.critical(self, "Errore", "Il file csv deve avere le seguenti colonne: Studente, Materia, Voto, Presenze")
                    return

                QMessageBox.information(self, "Successo", f"File: {file_name} caricato con successo!")
                self.update_filters()
                self.update_table_and_plot()
                
            except Exception as e:
                QMessageBox.critical(self, "Errore", f"Il file csv non può essere letto!")
    
    def update_filters(self):
        # Disattiva i segnali del widget, es segnali: currentIndexChanged
        self.student_filter.blockSignals(True)
        self.subject_filter.blockSignals(True) 

        self.student_filter.clear()
        self.subject_filter.clear()
        
        self.student_filter.addItem("Tutti")
        self.student_filter.addItems(sorted(self.student_data["Studente"].unique()))
        
        self.subject_filter.addItem("Tutte")
        self.subject_filter.addItems(sorted(self.student_data["Materia"].unique()))
        
        self.student_filter.blockSignals(False)
        self.subject_filter.blockSignals(False)
        
    def update_table_and_plot(self):
        if self.student_data.empty:
            return
        
        # Filtri
        df = self.student_data.copy() # prassi .copy() (non si modifica l'originale)
        student = self.student_filter.currentText()
        subject = self.subject_filter.currentText()
        if student != "Tutti":
            df = df[df["Studente"] == student]
        
        if subject != "Tutte":
            df = df[df["Materia"] == subject]
            
        
        # Ordina per voto secondo la scelta dell'utente
        ascending = True if self.sort_combo.currentText() == "Crescente" else False
        df = df.sort_values(by="Voto", ascending=ascending)

        # Aggiorna tabella
        self.table.setRowCount(len(df))
        self.table.setColumnCount(len(df.columns))
        self.table.setHorizontalHeaderLabels(df.columns)
        
        df = df.reset_index(drop=True) # resetta l'indice
        
        for i, row in df.iterrows():
            for j, col in enumerate(df.columns):
                self.table.setItem(i, j, QTableWidgetItem(str(row[col])))
        

        # Aggiorna grafico di default (media voti per materia)
        self.show_plot(plot_type="bar")
        
    def show_plot(self, plot_type="bar"):
        if self.student_data.empty:
            return

        df = self.student_data.copy()
        student = self.student_filter.currentText()
        subject = self.subject_filter.currentText()
        if student != "Tutti":
            df = df[df["Studente"] == student]
        
        if subject != "Tutte":
            df = df[df["Materia"] == subject]
    

       
    
        self.ax.clear()
        if plot_type == "bar":
            average_grades = df.groupby("Materia")["Voto"].mean()
            average_grades.plot(kind="bar", ax=self.ax, color="#f8f9fa")
            self.ax.set_ylabel("Voto Medio", color="#f8f9fa")
            self.ax.set_xticklabels(self.ax.get_xticklabels(), rotation=0, color="#f8f9fa")
            self.ax.set_title("Media Voti per materia", color="#f8f9fa")

       
        self.canvas.draw()
    
    def open_add_page(self):
        if self.student_data.empty:
            return 
        self.add_student = StudentPage(self.student_data, callback=self.refresh_data)
        self.add_student.show()
    
    def remove_student(self):
        
        selected_rows = self.table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "Errore", "Seleziona prima una riga da rimuovere!")
            return
        
        row_index = selected_rows[0].row()
        
        reply = QMessageBox.question(
            self, "Conferma Rimozione",
            f"Vuoi davvero rimuovere lo studente '{self.student_data.iloc[row_index]['Studente']}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.student_data.drop(index=row_index, inplace=True)
            self.student_data.reset_index(drop=True, inplace=True)

            # Aggiorna CSV se vuoi rendere la modifica permanente
            self.student_data.to_csv("students.csv", index=False)

            # Aggiorna tabella e grafico
            self.update_filters()
            self.update_table_and_plot()
            QMessageBox.information(self, "Successo", "Studente rimosso!")
    
    
     
        
    def refresh_data(self):
        self.update_filters()
        self.update_table_and_plot()
     
    def center_window(self):
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        x = (screen_geometry.width() - self.width()) // 2
        y = (screen_geometry.height() - self.height()) // 2
        self.move(x, y)
    
    
    
    
def main():
    app = QApplication(sys.argv)
    if "--from-login" not in sys.argv:
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Critical)
        msg_box.setWindowTitle("Errore")
        msg_box.setText("Si accede autenticandosi nella pagina di login!")
        msg_box.exec_()
        sys.exit(1)
    window = MenuPage()
    window.show()
    sys.exit(app.exec_()) # exec() execute method
    
if __name__ == '__main__':
    main()

