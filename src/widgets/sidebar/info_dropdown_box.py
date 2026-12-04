from typing import Any

from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QLabel,
    QLineEdit,
    QSizePolicy,
    QVBoxLayout,
)

from other.information_enum import InformationUpdateType


class InfoDropdownBox(QFrame):

    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """

    def __init__(
        self,
        update_type: InformationUpdateType,
        name: str,
        options: list[str],
        tooltip: str = "",
        *args,
        **kwargs,
    ):
        super().__init__(*args, *kwargs)

        self.update_type: InformationUpdateType = update_type
        self.name: str = name
        self.options: list[str] = options
        self.tooltip: str = tooltip

        self.setToolTip(self.tooltip)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(5)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        self.label: QLabel = QLabel(f"{self.name}")
        self.dropdown: QComboBox = QComboBox(editable=False)
        self.dropdown.insertItems(0, self.options)
        self.dropdown.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum
        )

        _ = self.dropdown.activated.connect(self._emit_stuff)

        self.main_layout.addWidget(self.label)
        self.main_layout.addWidget(self.dropdown)

    def _emit_stuff(self) -> None:
        self.info_updated.emit(self.update_type, self.dropdown.currentText())

    def set_value(self, value: Any) -> None:
        self.dropdown.setCurrentText(value)
