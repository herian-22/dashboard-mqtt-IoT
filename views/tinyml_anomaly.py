from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from components.charts import AnomalyChart

class TinyMLAnomalyView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("TINYML & ANOMALY ANALYSIS")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #eaf6ff;")
        layout.addWidget(title)
        
        self.chart = AnomalyChart()
        layout.addWidget(self.chart)
        
        # Additional metrics
        info_label = QLabel("ANOMALY THRESHOLD: 0.1754 | CURRENT MODEL: AUTOENCODER-V2")
        info_label.setObjectName("MutedText")
        layout.addWidget(info_label)
        
        layout.addStretch()
