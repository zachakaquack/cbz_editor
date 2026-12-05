from PySide6.QtCore import Signal
from PySide6.QtGui import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QGroupBox,
    QLabel,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
)
from cbz import AgeRating, ComicInfo, Format, Manga, YesNo

from other.information_enum import InformationUpdateType
from widgets.sidebar.info_dropdown_box import InfoDropdownBox
from widgets.sidebar.info_editor_box import InfoEditorBox


# this sucks. this is just a wrapper on ComicInformaitonScroller basically just to put it in a groupbox. :heart:
class ComicInformationFrame(QGroupBox):

    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setTitle("Comic Information")

        self.main_layout: QVBoxLayout = QVBoxLayout(self)
        self.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scroller: ComicInformationScroller = ComicInformationScroller()
        _ = self.scroller.info_updated.connect(self.info_updated.emit)
        self.main_layout.addWidget(self.scroller)

    def update_information(self, comic_info: ComicInfo | None) -> None:
        self.scroller.update_information(comic_info)


class ComicInformationScroller(QScrollArea):

    info_updated: Signal = Signal(InformationUpdateType, str)
    """
    sends out InformationUpdateType and str
    the string is the new value for corresponding InformationUpdateType
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.main_widget: QFrame = QFrame()
        self.main_layout: QGridLayout = QGridLayout(self.main_widget)
        self.main_widget.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(5)
        self.main_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter
        )

        self.setWidget(self.main_widget)
        self.setWidgetResizable(True)

        # this is gonna suck. to hide everything at the bottom of the file, i have hidden
        # all of the actual data into the self.add_everything function. but i cant avoid these:
        self.title: InfoEditorBox
        self.series: InfoEditorBox
        self.number: InfoEditorBox
        self.count: InfoEditorBox
        self.volume: InfoEditorBox
        self.year: InfoEditorBox
        self.month: InfoEditorBox
        self.day: InfoEditorBox
        self.writer: InfoEditorBox
        self.penciller: InfoEditorBox
        self.inker: InfoEditorBox
        self.colorist: InfoEditorBox
        self.letterer: InfoEditorBox
        self.cover_artist: InfoEditorBox
        self.editor: InfoEditorBox
        self.translator: InfoEditorBox
        self.publisher: InfoEditorBox
        self.imprint: InfoEditorBox
        self.genre: InfoEditorBox
        self.tags: InfoEditorBox
        self.web: InfoEditorBox
        self.language_iso: InfoEditorBox
        self.format: InfoDropdownBox
        self.black_white: InfoDropdownBox
        self.manga: InfoDropdownBox
        self.age_rating: InfoDropdownBox
        self.community_rating: InfoEditorBox
        self.summary: InfoEditorBox
        self.characters: InfoEditorBox
        self.teams: InfoEditorBox
        self.locations: InfoEditorBox
        self.story_arc: InfoEditorBox
        self.story_arc_number: InfoEditorBox
        self.main_character_or_team: InfoEditorBox
        self.scan_information: InfoEditorBox
        self.ean: InfoEditorBox
        self.book_price: InfoEditorBox
        self.add_everything()

    def update_information(self, comic_info: ComicInfo | None) -> None:
        if comic_info is None:
            self.title.set_value("Unknown Title")
            return

        self.title.set_value(f"{comic_info.title}")
        self.series.set_value(f"{comic_info.series}")
        self.number.set_value(f"{comic_info.number}")
        self.count.set_value(f"{comic_info.count}")
        self.volume.set_value(f"{comic_info.volume}")
        self.year.set_value(f"{comic_info.year}")
        self.month.set_value(f"{comic_info.month}")
        self.day.set_value(f"{comic_info.day}")
        self.writer.set_value(f"{comic_info.writer}")
        self.penciller.set_value(f"{comic_info.penciller}")
        self.inker.set_value(f"{comic_info.inker}")
        self.colorist.set_value(f"{comic_info.colorist}")
        self.letterer.set_value(f"{comic_info.letterer}")
        self.cover_artist.set_value(f"{comic_info.cover_artist}")
        self.editor.set_value(f"{comic_info.editor}")
        self.translator.set_value(f"{comic_info.translator}")
        self.publisher.set_value(f"{comic_info.publisher}")
        self.imprint.set_value(f"{comic_info.imprint}")
        self.genre.set_value(f"{comic_info.genre}")
        self.tags.set_value(f"{comic_info.tags}")
        self.web.set_value(f"{comic_info.web}")
        self.language_iso.set_value(f"{comic_info.language_iso}")
        self.format.set_value(f"{comic_info.format}")
        self.black_white.set_value(f"{comic_info.black_white}")
        match comic_info.manga:
            case Manga.UNKNOWN:
                self.manga.set_value("Unknown")
            case Manga.YES:
                self.manga.set_value("Right to Left (Manga)")
            case Manga.NO:
                self.manga.set_value("Left to Right (Comic)")
            case Manga.YES_AND_RIGHT_TO_LEFT:
                self.manga.set_value("Left to Right (Manga)")
        self.age_rating.set_value(f"{comic_info.age_rating}")
        self.community_rating.set_value(f"{comic_info.community_rating}")
        self.summary.set_value(f"{comic_info.summary}")
        self.characters.set_value(f"{comic_info.characters}")
        self.teams.set_value(f"{comic_info.teams}")
        self.locations.set_value(f"{comic_info.locations}")
        self.story_arc.set_value(f"{comic_info.story_arc}")
        self.story_arc_number.set_value(f"{comic_info.story_arc_number}")
        self.main_character_or_team.set_value(f"{comic_info.main_character_or_team}")
        self.scan_information.set_value(f"{comic_info.scan_information}")
        self.ean.set_value(f"{comic_info.ean}")
        self.book_price.set_value(f"{comic_info.book_price}")

    def add_everything(self) -> None:
        self.title = InfoEditorBox(
            InformationUpdateType.TITLE,
            "Chapter Title",
            tooltip="Chapter / Issue title",
        )
        self.series = InfoEditorBox(
            InformationUpdateType.SERIES, "Series", tooltip="Series Name"
        )
        self.number = InfoEditorBox(
            InformationUpdateType.NUMBER,
            "Chapter Number",
            tooltip="Chapter / Issue Number",
        )
        self.count = InfoEditorBox(
            InformationUpdateType.COUNT, "Count", tooltip="Total number of issues"
        )
        self.volume = InfoEditorBox(
            InformationUpdateType.VOLUME,
            "Volume",
            tooltip="Volume Number",
        )
        self.year = InfoEditorBox(
            InformationUpdateType.YEAR, "Year", tooltip="Publication year"
        )
        self.month = InfoEditorBox(
            InformationUpdateType.MONTH, "Month", tooltip="Publication month"
        )
        self.day = InfoEditorBox(
            InformationUpdateType.DAY, "Day", tooltip="Publication day"
        )
        self.writer = InfoEditorBox(
            InformationUpdateType.WRITER,
            "Writer(s)",
            tooltip="Writer(s), comma-separated",
        )
        self.penciller = InfoEditorBox(
            InformationUpdateType.PENCILLER,
            "Penciller(s)",
            tooltip="Penciller(s), comma-separated",
        )
        self.inker = InfoEditorBox(
            InformationUpdateType.INKER, "Inker(s)", tooltip="Inker(s), comma-separated"
        )
        self.colorist = InfoEditorBox(
            InformationUpdateType.COLORIST,
            "Colorist(s)",
            tooltip="Colorist(s), comma-separated",
        )
        self.letterer = InfoEditorBox(
            InformationUpdateType.LETTERER,
            "Letterer(s)",
            tooltip="Letterer(s), comma-separated",
        )
        self.cover_artist = InfoEditorBox(
            InformationUpdateType.COVER_ARTIST,
            "Cover Artist(s)",
            tooltip="Cover Artist(s), comma-separated",
        )
        self.editor = InfoEditorBox(
            InformationUpdateType.EDITOR,
            "Editor(s)",
            tooltip="Editor(s), comma-separated",
        )
        self.translator = InfoEditorBox(
            InformationUpdateType.TRANSLATOR,
            "Translator(s)",
            tooltip="Translator(s), comma-separated",
        )
        self.publisher = InfoEditorBox(
            InformationUpdateType.PUBLISHER,
            "Publisher(s)",
            tooltip="Publisher(s), comma-separated",
        )
        self.imprint = InfoEditorBox(
            InformationUpdateType.IMPRINT, "Imprint", tooltip="Publisher imprint"
        )
        self.genre = InfoEditorBox(
            InformationUpdateType.GENRE, "Genre(s)", tooltip="Genre(s), comma-separated"
        )
        self.tags = InfoEditorBox(
            InformationUpdateType.TAGS, "Tag(s)", tooltip="Tag(s), comma-separated"
        )
        self.web = InfoEditorBox(
            InformationUpdateType.WEB, "Web URL", tooltip="Web URL"
        )
        self.language_iso = InfoEditorBox(
            InformationUpdateType.LANGUAGE_ISO,
            "Language ISO",
            tooltip='ISO language code (e.g., "en", "fr")',
        )
        self.format = InfoDropdownBox(
            InformationUpdateType.FORMAT,
            "Format",
            options=[item for item in Format],
            tooltip="Publication format",
        )
        self.black_white = InfoDropdownBox(
            InformationUpdateType.BLACK_WHITE,
            "Black & White",
            options=[item for item in YesNo],
            tooltip="Is manga in black and white?",
        )
        self.manga = InfoDropdownBox(
            InformationUpdateType.MANGA,
            "Reading Direction",
            options=[
                "Unknown",
                "Right to Left (Manga)",
                "Left to Right (Comic)",
                "Left to Right (Manga)",
            ],
            tooltip="Direction of manga to be read",
        )
        self.age_rating = InfoDropdownBox(
            InformationUpdateType.AGE_RATING,
            "Age Rating",
            options=[item for item in AgeRating],
            tooltip="Content age rating",
        )
        self.community_rating = InfoEditorBox(
            InformationUpdateType.COMMUNITY_RATING,
            "Community Rating",
            tooltip="Community Rating (0.0-5.0)",
        )
        self.summary = InfoEditorBox(
            InformationUpdateType.SUMMARY, "Summary", tooltip="Synopsis/description"
        )
        self.characters = InfoEditorBox(
            InformationUpdateType.CHARACTERS,
            "Character(s)",
            tooltip="Character name(s), comma-separated",
        )
        self.teams = InfoEditorBox(
            InformationUpdateType.TEAMS,
            "Team(s)",
            tooltip="Team name(s), comma-separated",
        )
        self.locations = InfoEditorBox(
            InformationUpdateType.LOCATIONS,
            "Location(s)",
            tooltip="Location(s), comma-separated",
        )
        self.story_arc = InfoEditorBox(
            InformationUpdateType.STORY_ARC, "Story Arc", tooltip="Story arc name"
        )
        self.story_arc_number = InfoEditorBox(
            InformationUpdateType.STORY_ARC_NUMBER,
            "Story Arc Number",
            tooltip="Position in story arc",
        )
        self.main_character_or_team = InfoEditorBox(
            InformationUpdateType.MAIN_CHARACTER_OR_TEAM,
            "Main Character or Team",
            tooltip="Primary character or team",
        )
        self.scan_information = InfoEditorBox(
            InformationUpdateType.SCAN_INFORMATION,
            "Scan Information",
            tooltip="Scan / digitization notes",
        )
        self.ean = InfoEditorBox(
            InformationUpdateType.EAN, "EAN / ISBN", tooltip="Book's EAN / ISBN"
        )
        self.book_price = InfoEditorBox(
            InformationUpdateType.BOOK_PRICE, "Book Price", tooltip="Cover price"
        )

        COLUMN_COUNT: int = 2
        # https://stackoverflow.com/a/69051677
        members: list[InfoEditorBox | InfoDropdownBox] = [
            v
            for v in self.__dict__.values()
            if isinstance(v, InfoEditorBox) or isinstance(v, InfoDropdownBox)
        ]
        for i in range(len(members)):
            member, row, column = members[i], i // COLUMN_COUNT, i % COLUMN_COUNT
            self.main_layout.addWidget(member, row, column)

            # does not work for some reason, so we must add it manually. kill everything
            _ = member.info_updated.connect(self.info_updated.emit)
