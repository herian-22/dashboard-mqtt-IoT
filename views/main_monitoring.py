from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel
from PySide6.QtCore import Qt
from components.cards import HeroCard
from components.indicators import AnomalyBanner, MQTTPill
from components.charts import Sparkline

class MainMonitoringView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Header
        header = QHBoxLayout()
        title = QLabel("SYSTEM MONITORING")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #eaf6ff;")
        mqtt_pill = MQTTPill()
        header.addWidget(title)
        header.addStretch()
        header.addWidget(mqtt_pill)
        layout.addLayout(header)
        
        # Anomaly Banner
        self.banner = AnomalyBanner()
        layout.addWidget(self.banner)
        
        # Grid for Hero Cards
        grid = QGridLayout()
        grid.setSpacing(15)
        
        self.card_temp = HeroCard("Temperature", "24.5", "°C")
        self.card_hum = HeroCard("Humidity", "62", "%", shadow_color="#66ccff")
        self.card_power = HeroCard("Power", "124", "W", shadow_color="#00ffd5")
        self.card_uptime = HeroCard("Uptime", "12:45:08", "", shadow_color="#66ccff")
        
        # Add Sparklines inside cards (simplified for demo)
        self.spark_temp = Sparkline(color="#00ffd5")
        self.spark_temp.setFixedHeight(40)
        self.card_temp.layout().addWidget(self.spark_temp)
        
        self.spark_hum = Sparkline(color="#66ccff")
        self.spark_hum.setFixedHeight(40)
        self.card_hum.layout().addWidget(self.spark_hum)
        
        grid.addWidget(self.card_temp, 0, 0)
        grid.addWidget(self.card_hum, 0, 1)
        grid.addWidget(self.card_power, 1, 0)
        grid.addWidget(self.card_uptime, 1, 1)
        
        layout.addLayout(grid)
        layout.addStretch()
