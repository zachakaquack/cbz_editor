from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QFrame, QSizePolicy, QVBoxLayout
from cbz import ComicInfo, PageInfo

from other.information_enum import InformationUpdateType
from widgets.sidebar.comic_information_frame import ComicInformationFrame
from widgets.sidebar.page_information_frame import PageInformationFrame


class MainInformationFrame(QFrame):

    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(15)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        self.comic_information: ComicInformationFrame = ComicInformationFrame()
        self.page_information: PageInformationFrame = PageInformationFrame()

        self.comic_information.info_updated.connect(self.info_updated.emit)
        self.page_information.info_updated.connect(self.info_updated.emit)

        self.main_layout.addWidget(self.comic_information)
        self.main_layout.addWidget(self.page_information)

    def update_information(
        self, comic_info: ComicInfo | None, current_page_info: PageInfo | None
    ) -> None:
        self.comic_information.update_information(comic_info)
        self.page_information.update_information(current_page_info)

    def reset_info(self) -> None:
        self.comic_information.update_information(ComicInfo(title=""))
        self.page_information.update_information(PageInfo())
