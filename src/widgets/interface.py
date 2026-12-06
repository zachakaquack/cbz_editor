from pathlib import Path

from PySide6.QtGui import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QSizePolicy,
)
from cbz import PageInfo

from other.comic_model import ComicModel
from widgets.sidebar.main_sidebar import MainSidebar
from widgets.viewer.viewer_handler_frame import ViewerHandlerFrame


class Interface(QFrame):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.model: ComicModel = ComicModel()

        self.main_layout: QHBoxLayout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(10)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.viewer_handler_frame: ViewerHandlerFrame = ViewerHandlerFrame()
        self.super_awesome_sidebar: MainSidebar = MainSidebar()

        self.main_layout.addWidget(self.viewer_handler_frame)
        self.main_layout.addWidget(self.super_awesome_sidebar)

        _ = self.viewer_handler_frame.new_page_clicked.connect(
            self.we_gon_update_this_page_or_die_trying
        )
        _ = self.viewer_handler_frame.pages_reordered.connect(
            self.model.update_page_order
        )
        _ = self.viewer_handler_frame.switched_to_manga.connect(
            lambda: self.super_awesome_sidebar.viewer_tab.width_box.setEnabled(False)
        )

        _ = self.super_awesome_sidebar.action_sent.connect(
            self.model.handle_new_page_action
        )
        _ = self.super_awesome_sidebar.info_updated.connect(
            self.model.handle_updated_information
        )
        _ = self.super_awesome_sidebar.width_value_changed.connect(
            self.viewer_handler_frame.long_strip_viewer.change_width
        )

        _ = self.model.new_cbz_loaded.connect(self.we_gon_reload_this_cbz_or_die_trying)
        _ = self.model.pages_updated.connect(
            self.we_gon_reload_all_our_pages_or_die_trying
        )

        # (broken) manga test
        # self.load_new_cbz_path(
        #     Path(
        #         "/home/zach/Desktop/python/atsupagefixergui/What You Love Youll Do Well - c0002 - Ch.3 Chapter 3.cbz"
        #     )
        # )

        # (normal) longstrip test
        # self.load_new_cbz_path(
        #     Path("/home/zach/Desktop/python/atsupagefixergui/tutorial_c0001.cbz")
        # )

    def switch_to_manga(self) -> None:
        _ = self.viewer_handler_frame.switcher.switchTo("manga")
        self.viewer_handler_frame.load_pages(None)
        self.super_awesome_sidebar.viewer_tab.width_box.setEnabled(False)

    def switch_to_long_strip(self) -> None:
        _ = self.viewer_handler_frame.switcher.switchTo("long_strip")
        self.viewer_handler_frame.load_pages(None)
        self.super_awesome_sidebar.viewer_tab.width_box.setEnabled(True)

    def switch_to_no_pages(self) -> None:
        _ = self.viewer_handler_frame.switcher.switchTo("no_pages")
        self.viewer_handler_frame.reset_pages()

    def load_new_cbz_path(self, cbz_path: Path) -> None:
        self.model.update_current_cbz_path(cbz_path)

    def we_gon_reload_this_cbz_or_die_trying(self) -> None:
        self.viewer_handler_frame.load_pages(self.model.get_all_pages_pageinfo())
        self.super_awesome_sidebar.information_tab.update_information(
            self.model.cbz, self.model.clicked_page
        )

    def we_gon_reload_all_our_pages_or_die_trying(self) -> None:
        self.super_awesome_sidebar.information_tab.update_information(
            self.model.cbz, self.model.clicked_page
        )

        active = self.viewer_handler_frame.switcher.active_switch
        if active:
            if active[0] == "no_pages":
                _ = self.viewer_handler_frame.switcher.switchTo("manga")
                # tell it to reload all the pages
                self.viewer_handler_frame.load_pages(None)

    def we_gon_update_this_page_or_die_trying(
        self, new_page_info: PageInfo, new_page_index: int
    ) -> None:
        self.model.update_current_page(new_page_info, new_page_index)
        self.super_awesome_sidebar.information_tab.update_information(
            self.model.cbz, self.model.clicked_page
        )
