import pyqtgraph as pg
from PySide6.QtWidgets import QFrame, QVBoxLayout
from PySide6.QtCore import Qt
import numpy as np

class Sparkline(QFrame):
    def __init__(self, color="#00ffd5", parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground(None)
        self.plot_widget.setMouseEnabled(x=False, y=False)
        self.plot_widget.hideAxis('bottom')
        self.plot_widget.hideAxis('left')
        
        self.curve = self.plot_widget.plot(pen=pg.mkPen(color=color, width=2))
        self.layout.addWidget(self.plot_widget)
        self.data = np.zeros(30)
        
    def update_data(self, new_val):
        self.data = np.roll(self.data, -1)
        self.data[-1] = new_val
        self.curve.setData(self.data)

class AnomalyChart(QFrame):
    def __init__(self, title="RECONSTRUCTION ERROR", threshold=0.1754, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 10, 10, 10)
        
        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setBackground(None)
        self.plot_widget.showGrid(x=True, y=True, alpha=0.1)
        
        # Styling axes
        styles = {"color": "#9aa6b2", "font-size": "10px"}
        self.plot_widget.setLabel("left", "Error", **styles)
        self.plot_widget.setLabel("bottom", "Time", **styles)
        
        # Curves
        self.curve = self.plot_widget.plot(pen=pg.mkPen(color="#66ccff", width=2))
        
        # Threshold line
        self.threshold_line = pg.InfiniteLine(pos=threshold, angle=0, pen=pg.mkPen(color="#ff6ec7", width=1, style=Qt.DashLine))
        self.plot_widget.addItem(self.threshold_line)
        
        self.layout.addWidget(self.plot_widget)
        self.data = np.zeros(100)
        
    def update_data(self, new_val):
        self.data = np.roll(self.data, -1)
        self.data[-1] = new_val
        self.curve.setData(self.data)
        
        # Change color if above threshold
        if new_val > self.threshold_line.value():
            self.curve.setPen(pg.mkPen(color="#ff6ec7", width=2))
        else:
            self.curve.setPen(pg.mkPen(color="#66ccff", width=2))
