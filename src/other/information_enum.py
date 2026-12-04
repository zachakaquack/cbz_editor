from enum import Enum


class InformationUpdateType(Enum):
    BLANK = 0  # use when editable=false in the editor box
    PAGE_TYPE = 1  # PageType in PageInfo
    IS_DOUBLE_PAGE = 2  # is page a double-spread?

    TITLE = 3
    SERIES = 4
    NUMBER = 5
    COUNT = 6
    VOLUME = 7
    YEAR = 8
    MONTH = 9
    DAY = 10
    WRITER = 11
    PENCILLER = 12
    INKER = 13
    COLORIST = 14
    LETTERER = 15
    COVER_ARTIST = 16
    EDITOR = 17
    TRANSLATOR = 18
    PUBLISHER = 19
    IMPRINT = 20
    GENRE = 21
    TAGS = 22
    WEB = 23
    LANGUAGE_ISO = 24
    FORMAT = 25
    BLACK_WHITE = 26
    MANGA = 27
    AGE_RATING = 28
    COMMUNITY_RATING = 29
    SUMMARY = 30
    CHARACTERS = 31
    TEAMS = 32
    LOCATIONS = 33
    STORY_ARC = 34
    STORY_ARC_NUMBER = 35
    MAIN_CHARACTER_OR_TEAM = 36
    SCAN_INFORMATION = 37
    EAN = 38
    BOOK_PRICE = 39
