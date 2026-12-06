from pathlib import Path
from typing import override

from PySide6 import QtGui
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFileDialog,
    QLabel,
    QMainWindow,
    QApplication,
    QPushButton,
    QStyle,
    QVBoxLayout,
)
import sys

from consts import Colors
from widgets.interface import Interface
from widgets.main_menu import MainMenu
from widgets.windows.combiner_window import CombinerWindow
from widgets.windows.separator_window import SeparatorWindow


class MainWindow(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setStyleSheet(
            f"background-color: {Colors.main_bg}; color: {Colors.main_color}; font-size: 14px;"
        )

        # a bit smaller than 1920x1080, same aspect ratio tho
        self.setFixedSize(1664, 936)
        self.interface: Interface = Interface()
        self.setCentralWidget(self.interface)

        # for "Save (.cbz)" option
        self.previously_saved_location: Path | None = None

        # windows
        self.combiner_window: CombinerWindow | None = None
        self.separator_window: SeparatorWindow | None = None

        # lovely
        self.my_epic_menu: MainMenu = MainMenu()
        _ = self.my_epic_menu.new_cbz.connect(self.interface.model.create_new_cbz)
        _ = self.my_epic_menu.load_new_cbz.connect(self.load_new_cbz)
        _ = self.my_epic_menu.close_current_cbz.connect(self.close_current_cbz)
        _ = self.my_epic_menu.save_cbz.connect(self.save_cbz)
        _ = self.my_epic_menu.save_as_cbz.connect(self.save_as_cbz)

        _ = self.my_epic_menu.switch_to_manga.connect(self.interface.switch_to_manga)
        _ = self.my_epic_menu.switch_to_long_strip.connect(
            self.interface.switch_to_long_strip
        )
        _ = self.my_epic_menu.combine_cbz.connect(self.handle_combiner)
        _ = self.my_epic_menu.separate_cbz.connect(self.handle_separator)

        _ = self.my_epic_menu.undo.connect(self.interface.model.edit_stack.undo)
        _ = self.my_epic_menu.redo.connect(self.interface.model.edit_stack.redo)
        self.setMenuBar(self.my_epic_menu)

    def get_multiple_cbz_dialog(self) -> list[str]:
        popup: QFileDialog = QFileDialog()
        popup.setWindowTitle("Choose .cbz Files...")
        popup.setFileMode(QFileDialog.FileMode.ExistingFiles)
        popup.setNameFilter("Comic Files (*.cbz)")
        _ = popup.exec()
        return popup.selectedFiles()

    def handle_combiner(self) -> None:
        if self.combiner_window is None:
            self.combiner_window = CombinerWindow(parent=self)
        self.combiner_window.setGeometry(
            QStyle.alignedRect(
                Qt.LayoutDirection.LeftToRight,
                Qt.AlignmentFlag.AlignCenter,
                self.combiner_window.size(),
                self.rect(),
            )
        )

        comic_files: list[str] = self.get_multiple_cbz_dialog()
        self.combiner_window.load_files(comic_files)

        self.combiner_window.show()

    def handle_separator(self) -> None:
        if self.separator_window is None:
            self.separator_window = SeparatorWindow(parent=self)
        self.separator_window.setGeometry(
            QStyle.alignedRect(
                Qt.LayoutDirection.LeftToRight,
                Qt.AlignmentFlag.AlignCenter,
                self.separator_window.size(),
                self.rect(),
            )
        )
        self.separator_window.show()

    def close_current_cbz(self) -> None:
        # reset model
        self.interface.model.close_current_cbz()

        # reset sidebar
        self.interface.super_awesome_sidebar.information_tab.reset_info()

        # reset pages
        self.interface.switch_to_no_pages()

    def save_cbz(self) -> None:
        if not self.previously_saved_location:
            popup: QFileDialog = QFileDialog()
            temp_location = popup.getSaveFileName(
                self,
                "Save .cbz File...",
                dir=self.interface.model.prepare_filename(),
                filter="All Files(*);;Comic Files(*.cbz)",
            )[0]
            if not temp_location:
                return
            self.previously_saved_location = Path(temp_location)

        self.interface.model.save_cbz_to(self.previously_saved_location)

    def save_as_cbz(self) -> None:
        popup: QFileDialog = QFileDialog()
        save_location = popup.getSaveFileName(
            self,
            "Save .cbz File...",
            dir=self.interface.model.prepare_filename(),
            filter="All Files(*);;Comic Files(*.cbz)",
        )[0]
        if not save_location:
            return
        self.interface.model.save_cbz_to(Path(save_location))

    def open_cbz_picker(self) -> list[str]:
        popup: QFileDialog = QFileDialog()
        popup.setWindowTitle("Choose .cbz File...")
        popup.setFileMode(QFileDialog.FileMode.ExistingFile)
        popup.setNameFilter("Comic File (*.cbz)")
        _ = popup.exec()
        return popup.selectedFiles()

    def load_new_cbz(self) -> None:
        files = self.open_cbz_picker()
        if files:
            self.interface.model.update_current_cbz_path(Path(f"{files[0]}"))

    def _open_no_file_selected_dialog(self) -> None:
        popup: QDialog = QDialog()
        layout: QVBoxLayout = QVBoxLayout()
        label: QLabel = QLabel("Please select a .cbz file!")
        button: QPushButton = QPushButton("okay sorry... i'll select one next time...")

        layout.addWidget(label)
        layout.addWidget(button)
        _ = button.clicked.connect(popup.close)

        popup.setWindowTitle("Error...")
        popup.setLayout(layout)
        _ = popup.exec()

    @override
    def keyPressEvent(self, event: QKeyEvent, /) -> None:
        if event.key() == Qt.Key.Key_Escape:
            if self.combiner_window is not None:
                del self.combiner_window
            if self.separator_window is not None:
                del self.separator_window
            _ = self.close()

        return super().keyPressEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    QtGui.QImageReader.setAllocationLimit(0)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
