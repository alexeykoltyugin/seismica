import sys
import segyio
import numpy as np
import pyqtgraph as pg
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget,
                               QVBoxLayout, QHBoxLayout, QSlider, QLabel, QSplitter)
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Training Data Preparer")
        self.resize(1200, 800)
        file_path = '../data/synthetic_cube.sgy'
        with segyio.open(file_path, "r", iline=189, xline=193) as f:
            self.cube = segyio.tools.cube(f)
            self.cube = np.transpose(self.cube, (1, 0, 2))

        self.n_x, self.n_y, self.n_samples = self.cube.shape
        self.slider = None
        self.time_label = None
        self.image_view = None
        self.setupUi()
        self.create_callbacks()

    def setupUi(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        self.splitter = QSplitter(Qt.Horizontal)

        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        self.time_label = QLabel(f"Время: 0 / {self.n_samples - 1}")
        left_layout.addWidget(self.time_label)

        self.slider = QSlider(Qt.Horizontal)
        self.slider.setMinimum(0)
        self.slider.setMaximum(self.n_samples - 1)
        self.slider.setValue(0)
        left_layout.addWidget(self.slider)
        left_layout.addStretch()

        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        pg.setConfigOptions(imageAxisOrder='row-major')
        self.image_view = pg.ImageView()
        right_layout.addWidget(self.image_view)

        self.splitter.addWidget(left_widget)
        self.splitter.addWidget(right_widget)
        self.splitter.setSizes([200, 1000])

        main_layout.addWidget(self.splitter)
        self.update_image(0)

    def create_callbacks(self):
        self.slider.valueChanged.connect(self.update_image)

    def update_image(self, time_idx):
        self.time_label.setText(f"Время: {time_idx} / {self.n_samples - 1}")
        slice_2d = self.cube[:, :, time_idx]
        self.image_view.setImage(slice_2d.T, autoLevels=True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())