from PySide6.QtCore import Signal
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenu, QMenuBar

from consts import Colors


class MainMenu(QMenuBar):

    new_cbz: Signal = Signal()
    load_new_cbz: Signal = Signal()
    close_current_cbz: Signal = Signal()
    save_cbz: Signal = Signal()
    save_as_cbz: Signal = Signal()

    combine_cbz: Signal = Signal()
    separate_cbz: Signal = Signal()

    undo: Signal = Signal()
    redo: Signal = Signal()

    switch_to_manga: Signal = Signal()
    switch_to_long_strip: Signal = Signal()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setStyleSheet(f"background-color: {Colors.menubar_bg}; font-size: 16px;")

        self.file_menu: QMenu = self.addMenu("&File")

        self.load_new_cbz_action: QAction = QAction("Load New .cbz")
        self.new_cbz_action: QAction = QAction("Create Blank .cbz")
        self.close_cbz_action: QAction = QAction("Close Current .cbz")

        # on first go, it does not overwrite the existing; you must explicitly save over it
        self.save_cbz_action: QAction = QAction("Save (.cbz)")
        self.save_as_cbz_action: QAction = QAction("Save As (.cbz)")

        _ = self.load_new_cbz_action.triggered.connect(self.load_new_cbz.emit)
        _ = self.new_cbz_action.triggered.connect(self.new_cbz.emit)
        _ = self.close_cbz_action.triggered.connect(self.close_current_cbz.emit)
        _ = self.save_cbz_action.triggered.connect(self.save_cbz.emit)
        _ = self.save_as_cbz_action.triggered.connect(self.save_as_cbz.emit)

        self.file_menu.addAction(self.new_cbz_action)
        self.file_menu.addAction(self.load_new_cbz_action)
        self.file_menu.addAction(self.close_cbz_action)
        self.file_menu.addAction(self.save_cbz_action)
        self.file_menu.addAction(self.save_as_cbz_action)

        self.cbz_options: QMenu = self.addMenu(".cbz Options")

        self.switch_to_manga_button: QAction = QAction("Switch to Manga")
        self.switch_long_strip_btn: QAction = QAction("Switch to Long Strip")
        self.combine_cbz_action: QAction = QAction("Combine .cbz Files")
        self.separate_cbz_action: QAction = QAction("Separate .cbz Files")

        _ = self.switch_to_manga_button.triggered.connect(self.switch_to_manga.emit)
        _ = self.switch_long_strip_btn.triggered.connect(self.switch_to_long_strip.emit)
        _ = self.combine_cbz_action.triggered.connect(self.combine_cbz)
        _ = self.separate_cbz_action.triggered.connect(self.separate_cbz)

        self.cbz_options.addAction(self.switch_to_manga_button)
        self.cbz_options.addAction(self.switch_long_strip_btn)
        self.cbz_options.addAction(self.combine_cbz_action)
        self.cbz_options.addAction(self.separate_cbz_action)

        self.undo_button: QAction = QAction("Undo")
        self.redo_button: QAction = QAction("Redo")

        _ = self.undo_button.triggered.connect(self.undo.emit)
        _ = self.redo_button.triggered.connect(self.redo.emit)

        self.addAction(self.undo_button)
        self.addAction(self.redo_button)
