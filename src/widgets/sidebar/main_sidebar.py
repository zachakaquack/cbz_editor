from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QSizePolicy, QTabWidget, QVBoxLayout

from consts import Colors
from other.information_enum import InformationUpdateType
from widgets.sidebar.actions_frame import ActionsFrame
from widgets.sidebar.main_information_frame import MainInformationFrame
from other.page_actions_enum import PageActions
from widgets.sidebar.viewer_controls_frame import ViewerControlsFrame


class MainSidebar(QTabWidget):

    action_sent: Signal = Signal(PageActions)
    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """
    width_value_changed: Signal = Signal(float)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setStyleSheet(f"background-color: {Colors.sidebar_bg};")
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setMinimumWidth(640)  # MAGIC: just a random number i picked

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        self.information_tab: MainInformationFrame = MainInformationFrame()
        self.actions_tab: ActionsFrame = ActionsFrame()
        self.viewer_tab: ViewerControlsFrame = ViewerControlsFrame()

        _ = self.addTab(self.information_tab, "Information")
        _ = self.addTab(self.actions_tab, "Actions")
        _ = self.addTab(self.viewer_tab, "Viewer Controls")

        _ = self.information_tab.info_updated.connect(self.info_updated.emit)
        _ = self.actions_tab.action_sent.connect(self.action_sent.emit)
        _ = self.viewer_tab.width_value_changed.connect(self.width_value_changed.emit)
