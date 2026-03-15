from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout
from PySide6.QtCore import Qt
from components.indicators import CircularGauge

class PicoBenchmarkingView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        title = QLabel("PICO BENCHMARKING")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #eaf6ff;")
        layout.addWidget(title)
        
        metrics_grid = QGridLayout()
        
        self.cpu_gauge = CircularGauge("CPU")
        self.mem_gauge = CircularGauge("RAM")
        self.mem_gauge.value = 45 # Demo value
        
        metrics_grid.addWidget(self.cpu_gauge, 0, 0)
        metrics_grid.addWidget(self.mem_gauge, 0, 1)
        
        layout.addLayout(metrics_grid)
        
        # Latency Readout
        latency_card = QFrame()
        latency_card.setObjectName("Card")
        lat_layout = QVBoxLayout(latency_card)
        lat_title = QLabel("INFERENCE LATENCY")
        lat_title.setObjectName("MutedText")
        self.lat_value = QLabel("12.45 ms")
        self.lat_value.setStyleSheet("font-family: 'Consolas', monospace; font-size: 48px; color: #00ffd5; font-weight: bold;")
        
        lat_layout.addWidget(lat_title)
        lat_layout.addWidget(self.lat_value)
        layout.addWidget(latency_card)
        
        layout.addStretch()
