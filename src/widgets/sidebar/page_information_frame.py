from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QGridLayout, QGroupBox, QSizePolicy, QVBoxLayout
from cbz import PageInfo, PageType, YesNo

from other.information_enum import InformationUpdateType
from widgets.sidebar.info_dropdown_box import InfoDropdownBox
from widgets.sidebar.info_editor_box import InfoEditorBox


class PageInformationFrame(QGroupBox):

    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.setTitle("Page Information")

        self.main_layout: QGridLayout = QGridLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

        self.page_type: InfoDropdownBox = InfoDropdownBox(
            InformationUpdateType.PAGE_TYPE,
            "Page Type",
            [item for item in PageType],
            tooltip="What type of page is this?",
        )
        self.is_double: InfoDropdownBox = InfoDropdownBox(
            InformationUpdateType.IS_DOUBLE_PAGE,
            "Double Page",
            [item for item in YesNo],
            tooltip="Is this page a double-page / spread?",
        )
        self.image_size: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "Image Size (bytes)",
            editable=False,
            tooltip="Size of the page's image in bytes",
        )
        self.key: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "Key",
            editable=False,
            tooltip="Unknown. Just copied from source for completeness",
        )
        self.image_width: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "Page Width",
            editable=False,
            tooltip="Width of the current page in pixels",
        )
        self.image_height: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "Page Height",
            editable=False,
            tooltip="Height of the current page in pixels",
        )
        # internal fields
        self.name: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "Filename",
            editable=False,
            tooltip="File name of the page's actual image file",
        )
        self.suffix: InfoEditorBox = InfoEditorBox(
            InformationUpdateType.BLANK,
            "File Suffix",
            editable=False,
            tooltip="File format of the page's actual image file",
        )

        self.main_layout.addWidget(self.page_type, 0, 0)
        self.main_layout.addWidget(self.is_double, 0, 1)
        self.main_layout.addWidget(self.image_size, 1, 0)
        self.main_layout.addWidget(self.key, 1, 1)
        self.main_layout.addWidget(self.image_width, 2, 0)
        self.main_layout.addWidget(self.image_height, 2, 1)
        self.main_layout.addWidget(self.name, 4, 0)
        self.main_layout.addWidget(self.suffix, 4, 1)

        _ = self.page_type.info_updated.connect(self.info_updated.emit)
        _ = self.is_double.info_updated.connect(self.info_updated.emit)

    def update_information(self, page_info: PageInfo | None) -> None:
        if not page_info:
            return

        self.page_type.set_value(page_info.type)
        self.is_double.set_value("Yes" if page_info.double else "No")
        self.image_size.set_value(f"{page_info.image_size}")
        self.key.set_value(f"{page_info.key}")
        self.image_width.set_value(f"{page_info.image_width}")
        self.image_height.set_value(f"{page_info.image_height}")
        self.name.set_value(f"{page_info.name}")
        self.suffix.set_value(f"{page_info.suffix}")
