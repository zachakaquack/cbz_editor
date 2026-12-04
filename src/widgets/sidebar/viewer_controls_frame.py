from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QSizePolicy,
    QSlider,
    QVBoxLayout,
)

from consts import VIEWER_SCALE_AVG, VIEWER_SCALE_MAX, VIEWER_SCALE_MIN


class ViewerControlsFrame(QFrame):

    width_value_changed: Signal = Signal(float)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_layout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        self.width_box = self._WidthBox()
        self.width_box.value_changed.connect(self.emit_width_change)

        # set enabled to false by default, as both the no_pages splash and
        # the manga viewer don't use it. when we switch to .cbz, it gets re-enabled
        self.width_box.setEnabled(False)
        self.main_layout.addWidget(self.width_box)

    def emit_width_change(self, value: int) -> None:
        self.width_value_changed.emit(value / VIEWER_SCALE_AVG)

    class _WidthBox(QGroupBox):

        value_changed: Signal = Signal(int)

        def __init__(self, *args, **kwargs):
            super().__init__(*args, *kwargs)

            self.main_layout: QVBoxLayout = QVBoxLayout(self)
            self.setLayout(self.main_layout)
            self.main_layout.setContentsMargins(5, 5, 5, 5)
            self.main_layout.setSpacing(5)
            self.main_layout.setAlignment(
                Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
            )

            self.setTitle("Width")

            hlayout: QHBoxLayout = QHBoxLayout()
            hlayout.setSpacing(5)

            left: QLabel = QLabel(f"{VIEWER_SCALE_MIN}")
            right: QLabel = QLabel(f"{VIEWER_SCALE_MAX}")

            slider: QSlider = QSlider()
            slider.setOrientation(Qt.Orientation.Horizontal)
            slider.setRange(VIEWER_SCALE_MIN, VIEWER_SCALE_MAX)
            slider.setValue(VIEWER_SCALE_AVG)
            _ = slider.valueChanged.connect(self.value_changed)

            hlayout.addWidget(left)
            hlayout.addWidget(slider)
            hlayout.addWidget(right)

            self.main_layout.addLayout(hlayout)
