from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QFrame, QSizePolicy, QVBoxLayout
from cbz import ComicInfo

from other.page_actions_enum import PageActions
from widgets.sidebar.manipulation import ManipulationSidebarFrame


class ActionsFrame(QFrame):

    action_sent: Signal = Signal(PageActions)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(5)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        page_manip_frame: ManipulationSidebarFrame = ManipulationSidebarFrame()
        page_manip_frame.action_sent.connect(self.action_sent)
        self.main_layout.addWidget(page_manip_frame)
