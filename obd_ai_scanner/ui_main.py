import time
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QComboBox, QLabel, QTextEdit, QFrame, QTabWidget
)
from PySide6.QtCore import Qt

from obd_connection import OBDConnection
from scanner import scan_codes
from scan_progress import ScanProgress
from file_manager import save_scan
from monitor_window import MonitorWindow

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI OBD Scanner")
        self.resize(1300, 750) 

        # Transparencia y Ventana sin bordes
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.drag_pos = None

        self.connection = None
        self.connected = False
        self.last_codes = None
        self.last_diagnosis = None
        self.last_vehicle = None

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # PANEL IZQUIERDO
        self.left_card = QFrame()
        self.left_card.setObjectName("Card")
        left_layout = QVBoxLayout(self.left_card)
        left_layout.setContentsMargins(25, 25, 25, 25)
        
        self.close_btn = QPushButton("✖ Cerrar Aplicación")
        self.close_btn.setObjectName("CloseBtn")
        self.close_btn.clicked.connect(self.close)
        left_layout.addWidget(self.close_btn)
        
        left_layout.addSpacing(15)
        left_layout.addWidget(QLabel("DISPOSITIVO"))
        self.device_combo = QComboBox()
        self.device_combo.addItem("WiFi - ELM327")
        left_layout.addWidget(self.device_combo)

        self.connect_btn = QPushButton("Conectar")
        self.connect_btn.clicked.connect(self.toggle_connection)
        left_layout.addWidget(self.connect_btn)

        left_layout.addSpacing(15)
        left_layout.addWidget(QLabel("INFORMACIÓN DEL VEHÍCULO"))
        self.brand_combo = QComboBox()
        self.brand_combo.addItems(["Honda", "Pontiac"])
        left_layout.addWidget(self.brand_combo)

        self.model_combo = QComboBox()
        self.model_combo.addItems(["Accord", "G3"])
        left_layout.addWidget(self.model_combo)

        self.year_combo = QComboBox()
        self.year_combo.addItems(["2009", "2007"])
        left_layout.addWidget(self.year_combo)

        left_layout.addSpacing(15)
        self.scan_btn = QPushButton("Escanear Códigos")
        self.scan_btn.clicked.connect(self.scan_vehicle)
        left_layout.addWidget(self.scan_btn)

        self.monitor_btn = QPushButton("Modo Monitoreo")
        self.monitor_btn.clicked.connect(self.open_monitor)
        left_layout.addWidget(self.monitor_btn)

        # TERMINAL DE LOGS (DOBLE)
        left_layout.addSpacing(15)
        left_layout.addWidget(QLabel("TERMINAL DE ESTADO"))
        self.tabs_logs = QTabWidget()
        
        # Sistema (Texto Blanco vía ID SystemLog)
        self.log_output = QTextEdit()
        self.log_output.setObjectName("SystemLog")
        self.log_output.setReadOnly(True)
        self.tabs_logs.addTab(self.log_output, "Sistema")
        
        # Errores (Texto Rojo vía ID ErrorLog)
        self.error_output = QTextEdit()
        self.error_output.setObjectName("ErrorLog")
        self.error_output.setReadOnly(True)
        self.tabs_logs.addTab(self.error_output, "Errores")
        
        left_layout.addWidget(self.tabs_logs)

        # PANEL DERECHO
        self.right_card = QFrame()
        self.right_card.setObjectName("Card")
        right_layout = QVBoxLayout(self.right_card)
        right_layout.setContentsMargins(25, 25, 25, 25)

        right_layout.addWidget(QLabel("CÓDIGOS DE FALLA DETECTADOS"))
        self.codes_output = QTextEdit()
        self.codes_output.setReadOnly(True)
        self.codes_output.setFixedHeight(150)
        right_layout.addWidget(self.codes_output)

        right_layout.addWidget(QLabel("ANÁLISIS DE DIAGNÓSTICO IA"))
        self.diagnosis_output = QTextEdit()
        self.diagnosis_output.setReadOnly(True)
        right_layout.addWidget(self.diagnosis_output)

        buttons_layout = QHBoxLayout()
        self.save_btn = QPushButton("Guardar Reporte")
        self.save_btn.setObjectName("SecondaryBtn")
        self.save_btn.clicked.connect(self.save_results)

        self.clear_btn = QPushButton("Limpiar Todo")
        self.clear_btn.setObjectName("SecondaryBtn")
        self.clear_btn.clicked.connect(self.clear_results)

        buttons_layout.addWidget(self.save_btn)
        buttons_layout.addWidget(self.clear_btn)
        right_layout.addLayout(buttons_layout)

        main_layout.addWidget(self.left_card, 1)
        main_layout.addWidget(self.right_card, 2)

        container = QWidget()
        container.setObjectName("Container")
        container.setLayout(main_layout)
        container.setAttribute(Qt.WA_TranslucentBackground) 
        self.setCentralWidget(container)

    # --- LÓGICA DE LOGS ACTUALIZADA ---
    def log_sys(self, message):
        """Imprime en Sistema (Blanco)"""
        t = time.strftime("%H:%M:%S")
        self.log_output.append(f"[{t}] {message}")

    def log_err(self, message):
        """Imprime en Errores (Rojo)"""
        t = time.strftime("%H:%M:%S")
        self.error_output.append(f"[{t}] ERROR: {message}")
        self.tabs_logs.setCurrentIndex(1) # Salta a la pestaña de errores

    # --- MÉTODOS DE LA APP ---
    def toggle_connection(self):
        if not self.connected:
            self.log_sys("Conectando al scanner...")
            self.connection = OBDConnection()
            if self.connection.connect_wifi():
                self.connected = True
                self.connect_btn.setText("Desconectar")
                self.log_sys("Scanner vinculado con éxito.")
            else:
                self.log_err("Error de red: Scanner no encontrado.")
        else:
            self.connection.disconnect()
            self.connected = False
            self.connect_btn.setText("Conectar")
            self.log_sys("Scanner desconectado.")

    def scan_vehicle(self):
        if not self.connected:
            self.log_err("Acción denegada: Requiere conexión.")
            return
        self.log_sys("Iniciando análisis de fallas...")
        progress = ScanProgress()
        progress.show()
        try:
            result = scan_codes(self.connection)
            progress.close()
            codes = result["codes"]
            vehicle = f"{self.brand_combo.currentText()} {self.model_combo.currentText()} {self.year_combo.currentText()}"
            if not codes:
                self.codes_output.setText("SIN CÓDIGOS")
                diag = "Todo parece estar en orden."
            else:
                code_text = "\n".join([f"{c[0]} - {c[1]}" for c in codes])
                self.codes_output.setText(code_text)
                diag = result["diagnosis"]
            self.diagnosis_output.setText(diag)
            self.last_codes, self.last_diagnosis, self.last_vehicle = codes, diag, vehicle
            self.log_sys("Reporte de IA generado.")
        except Exception as e:
            progress.close()
            self.log_err(f"Fallo en escaneo: {str(e)}")

    def open_monitor(self):
        if not self.connected:
            self.log_err("Acción denegada: Requiere conexión.")
            return
        self.log_sys("Lanzando Live Monitor...")
        self.monitor = MonitorWindow(self.connection, "Vehiculo")
        self.monitor.show()

    def save_results(self):
        if not self.last_codes:
            self.log_err("Error: No hay datos para exportar.")
            return
        save_scan(self.last_vehicle, self.last_codes, self.last_diagnosis)
        self.log_sys("Reporte guardado localmente.")

    def clear_results(self):
        self.codes_output.clear()
        self.diagnosis_output.clear()
        self.log_sys("Datos de pantalla borrados.")

    # --- MOVIMIENTO DE VENTANA ---
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_pos:
            self.move(event.globalPos() - self.drag_pos)
            event.accept()