from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QProgressBar


class ScanProgress(QDialog):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Escaneando")
        self.setFixedSize(300,120)

        layout = QVBoxLayout()

        label = QLabel("Escaneando vehículo...")

        progress = QProgressBar()
        progress.setRange(0,0)

        layout.addWidget(label)
        layout.addWidget(progress)

        self.setLayout(layout)