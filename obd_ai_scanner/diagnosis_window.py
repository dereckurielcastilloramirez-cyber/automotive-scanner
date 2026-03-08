from PySide6.QtWidgets import QDialog, QVBoxLayout, QTextEdit


class DiagnosisWindow(QDialog):

    def __init__(self, text):
        super().__init__()

        self.setWindowTitle("Diagnóstico IA")
        self.setMinimumSize(600,400)

        layout = QVBoxLayout()

        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setText(text)

        layout.addWidget(self.text_area)

        self.setLayout(layout)