from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import QGridLayout, QGroupBox, QPushButton

from other.page_actions_enum import PageActions


class ManipulationSidebarFrame(QGroupBox):

    action_sent: Signal = Signal(PageActions)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setTitle("Page Manipulation")

        self.main_layout: QGridLayout = QGridLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(10)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        # don't you just love gui programming?
        join_right_over: QPushButton = QPushButton("Join Right (over)")
        join_right_under: QPushButton = QPushButton("Join Right (under)")

        join_right_remaining_over: QPushButton = QPushButton(
            "Join Right (over) (rest of pages)"
        )
        join_right_remaining_under: QPushButton = QPushButton(
            "Join Right (under) (rest of pages)"
        )

        remove_page: QPushButton = QPushButton("Remove Page")
        duplicate_page: QPushButton = QPushButton("Duplicate Page")

        add_page: QPushButton = QPushButton("Add Page")
        export_page: QPushButton = QPushButton("Export Page")

        self.main_layout.addWidget(join_right_over, 0, 0)
        self.main_layout.addWidget(join_right_under, 1, 0)

        self.main_layout.addWidget(join_right_remaining_over, 0, 1)
        self.main_layout.addWidget(join_right_remaining_under, 1, 1)

        self.main_layout.addWidget(remove_page)
        self.main_layout.addWidget(duplicate_page)

        self.main_layout.addWidget(add_page)
        self.main_layout.addWidget(export_page)

        _ = join_right_over.clicked.connect(
            lambda: self.action_sent.emit(PageActions.JOIN_RIGHT_OVER)
        )
        _ = join_right_under.clicked.connect(
            lambda: self.action_sent.emit(PageActions.JOIN_RIGHT_UNDER)
        )

        _ = join_right_remaining_over.clicked.connect(
            lambda: self.action_sent.emit(PageActions.JOIN_RIGHT_REMAINING_OVER)
        )
        _ = join_right_remaining_under.clicked.connect(
            lambda: self.action_sent.emit(PageActions.JOIN_RIGHT_REMAINING_UNDER)
        )

        _ = remove_page.clicked.connect(
            lambda: self.action_sent.emit(PageActions.REMOVE_PAGE)
        )
        _ = duplicate_page.clicked.connect(
            lambda: self.action_sent.emit(PageActions.DUPLICATE_PAGE)
        )

        _ = add_page.clicked.connect(
            lambda: self.action_sent.emit(PageActions.ADD_PAGE)
        )
        _ = export_page.clicked.connect(
            lambda: self.action_sent.emit(PageActions.EXPORT_PAGE)
        )
