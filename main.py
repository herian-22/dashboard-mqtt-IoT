import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QStackedWidget
from PySide6.QtCore import QTimer, Qt

from components.sidebar import Sidebar
from views.main_monitoring import MainMonitoringView
from views.pico_benchmarking import PicoBenchmarkingView
from views.tinyml_anomaly import TinyMLAnomalyView
from views.online_adaptation import OnlineAdaptationView

class AntigravityHMI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SmartCoop Antigravity HMI")
        self.resize(1200, 800)
        
        # Load Stylesheet
        with open("theme/style.qss", "r") as f:
            self.setStyleSheet(f.read())
            
        # Main Widget and Layout
        main_widget = QWidget()
        layout = QHBoxLayout(main_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setCentralWidget(main_widget)
        
        # Sidebar
        self.sidebar = Sidebar()
        layout.addWidget(self.sidebar)
        
        # Content Area (Stacked Widget)
        self.stack = QStackedWidget()
        layout.addWidget(self.stack)
        
        # Pages
        self.page_monitoring = MainMonitoringView()
        self.page_benchmarking = PicoBenchmarkingView()
        self.page_anomaly = TinyMLAnomalyView()
        self.page_adaptation = OnlineAdaptationView()
        
        self.stack.addWidget(self.page_monitoring)
        self.stack.addWidget(self.page_benchmarking)
        self.stack.addWidget(self.page_anomaly)
        self.stack.addWidget(self.page_adaptation)
        
        # Navigation
        self.sidebar.nav_changed.connect(self.stack.setCurrentIndex)
        
        # Data Simulation Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_telemetry)
        self.timer.start(1000)
        
        self.anomaly_timer = QTimer()
        self.anomaly_timer.timeout.connect(self.update_anomaly_data)
        self.anomaly_timer.start(200)

    def update_telemetry(self):
        # Monitoring Page
        temp = 24 + random.uniform(-0.5, 0.5)
        hum = 60 + random.uniform(-1, 1)
        self.page_monitoring.card_temp.update_value(f"{temp:.1f}")
        self.page_monitoring.card_hum.update_value(f"{int(hum)}")
        self.page_monitoring.spark_temp.update_data(temp)
        self.page_monitoring.spark_hum.update_data(hum)
        
        # Benchmarking Page
        cpu = 30 + random.uniform(0, 10)
        self.page_benchmarking.cpu_gauge.set_value(cpu)
        lat = 12.0 + random.uniform(0, 1)
        self.page_benchmarking.lat_value.setText(f"{lat:.2f} ms")

    def update_anomaly_data(self):
        # Anomaly Page Chart
        noise = random.uniform(0, 0.05)
        
        # Simulate occasional anomaly
        if random.random() > 0.98:
            val = 0.2 + random.uniform(0, 0.1)
        else:
            val = 0.05 + noise
            
        self.page_anomaly.chart.update_data(val)
        
        # Update Banner based on threshold
        is_anomaly = val > 0.1754
        self.page_monitoring.banner.set_anomaly(is_anomaly)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AntigravityHMI()
    window.show()
    sys.exit(app.exec())
