import sys
import os

# Agregar la carpeta del proyecto al PATH
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)
sys.path.append(os.path.join(current_dir, "utils"))

from PySide6.QtWidgets import QApplication
from ui_main import MainWindow

app = QApplication(sys.argv)

app.setStyleSheet("""
    /* Fondo principal: Oscuro con transparencia */
    QMainWindow, QWidget#Container {
        background-color: rgba(30, 30, 30, 215); 
    }

    /* Paneles traseros */
    QFrame#Card {
        background-color: rgba(20, 20, 20, 230);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 30);
    }

    QLabel {
        color: #dddddd;
        font-size: 12px;
        font-weight: bold;
        background: transparent;
    }

    /* Botones Naranja Cyclops */
    QPushButton {
        background-color: #f08200;
        color: black;
        font-weight: bold;
        padding: 10px;
        border-radius: 6px;
    }

    QPushButton:hover {
        background-color: #ff9914;
    }
    
    QPushButton#SecondaryBtn {
        background-color: rgba(70, 70, 70, 200);
        color: white;
        border: 1px solid rgba(255, 255, 255, 50);
    }

    QPushButton#CloseBtn {
        background-color: rgba(231, 76, 60, 200);
        color: white;
    }

    /* Pestañas de Logs */
    QTabWidget::pane {
        border: 1px solid rgba(255, 255, 255, 20);
        background: rgba(10, 10, 10, 150);
    }
    QTabBar::tab {
        background: rgba(45, 45, 45, 200);
        color: #888;
        padding: 8px 15px;
    }
    QTabBar::tab:selected {
        background: rgba(240, 130, 0, 200);
        color: black;
        font-weight: bold;
    }

    /* CONFIGURACIÓN DE COLORES DE TEXTO SOLICITADA */
    
    /* Logs de Sistema: Texto Blanco */
    QTextEdit#SystemLog {
        background-color: rgba(0, 0, 0, 180);
        color: #ffffff; 
        border: 1px solid rgba(255, 255, 255, 30);
        border-radius: 8px;
        font-family: 'Consolas', 'Monaco', monospace;
    }

    /* Logs de Errores: Texto Rojo */
    QTextEdit#ErrorLog {
        background-color: rgba(0, 0, 0, 180);
        color: #ff4444; 
        border: 1px solid rgba(255, 68, 68, 50);
        border-radius: 8px;
        font-family: 'Consolas', 'Monaco', monospace;
    }

    /* Otros inputs (Combos y Resultado IA) */
    QComboBox, QTextEdit {
        background-color: rgba(0, 0, 0, 180);
        color: #00eaff;
        border: 1px solid rgba(240, 130, 0, 80);
        border-radius: 8px;
        padding: 8px;
    }
""")

window = MainWindow()
window.show()

sys.exit(app.exec())