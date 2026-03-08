import time
import csv
import os
from datetime import datetime

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QHBoxLayout
)

from PySide6.QtCore import QTimer

import pyqtgraph as pg
import obd


class MonitorWindow(QMainWindow):

    def __init__(self, connection, vehicle_name):
        super().__init__()

        self.setWindowTitle("AI OBD Scanner - Live Monitor")
        self.resize(1000, 700)

        # conexión OBD existente
        self.connection = connection.connection

        self.vehicle_name = vehicle_name

        self.start_time = time.time()
        self.checkpoint_flag = False

        # crear carpeta scans si no existe
        if not os.path.exists("scans"):
            os.makedirs("scans")

        filename = f"scans/monitor_{self.vehicle_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        self.file = open(filename, "w", newline="")
        self.writer = csv.writer(self.file)

        self.writer.writerow([
            "time",
            "rpm",
            "speed",
            "coolant_temp",
            "maf",
            "throttle",
            "battery_voltage",
            "checkpoint"
        ])

        self.build_ui()

        # timer lectura sensores
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_data)
        self.timer.start(500)

    def build_ui(self):

        main_widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Live Engine Monitoring")
        title.setStyleSheet("font-size:18px;font-weight:bold;")

        layout.addWidget(title)

        self.graph_rpm = pg.PlotWidget(title="RPM")
        self.graph_temp = pg.PlotWidget(title="Coolant Temperature")
        self.graph_battery = pg.PlotWidget(title="Battery Voltage")

        layout.addWidget(self.graph_rpm)
        layout.addWidget(self.graph_temp)
        layout.addWidget(self.graph_battery)

        button_layout = QHBoxLayout()

        self.checkpoint_btn = QPushButton("Add Checkpoint")
        self.checkpoint_btn.clicked.connect(self.add_checkpoint)

        self.stop_btn = QPushButton("Finish Test")
        self.stop_btn.clicked.connect(self.stop_test)

        button_layout.addWidget(self.checkpoint_btn)
        button_layout.addWidget(self.stop_btn)

        layout.addLayout(button_layout)

        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)

        # datos gráficas

        self.x = []

        self.rpm_vals = []
        self.temp_vals = []
        self.battery_vals = []

        self.rpm_curve = self.graph_rpm.plot(self.x, self.rpm_vals)
        self.temp_curve = self.graph_temp.plot(self.x, self.temp_vals)
        self.battery_curve = self.graph_battery.plot(self.x, self.battery_vals)

    def update_data(self):

        t = round(time.time() - self.start_time, 2)

        rpm = self.get_value(obd.commands.RPM)
        speed = self.get_value(obd.commands.SPEED)
        coolant = self.get_value(obd.commands.COOLANT_TEMP)
        maf = self.get_value(obd.commands.MAF)
        throttle = self.get_value(obd.commands.THROTTLE_POS)
        battery = self.get_value(obd.commands.CONTROL_MODULE_VOLTAGE)

        checkpoint = ""

        if self.checkpoint_flag:
            checkpoint = "checkpoint"
            self.checkpoint_flag = False

        # guardar CSV

        self.writer.writerow([
            t,
            rpm,
            speed,
            coolant,
            maf,
            throttle,
            battery,
            checkpoint
        ])

        self.file.flush()

        # actualizar gráficas

        self.x.append(t)

        self.rpm_vals.append(rpm)
        self.temp_vals.append(coolant)
        self.battery_vals.append(battery)

        self.rpm_curve.setData(self.x, self.rpm_vals)
        self.temp_curve.setData(self.x, self.temp_vals)
        self.battery_curve.setData(self.x, self.battery_vals)

        # parar a los 10 minutos
        if t >= 600:
            self.stop_test()

    def get_value(self, command):

        try:

            response = self.connection.query(command)

            if response.value is None:
                return 0

            return float(response.value.magnitude)

        except:
            return 0

    def add_checkpoint(self):

        self.checkpoint_flag = True

    def stop_test(self):

        self.timer.stop()
        self.file.close()
        self.close()