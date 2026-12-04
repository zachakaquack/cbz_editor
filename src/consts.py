from dataclasses import dataclass

VIEWER_SCALE_MIN = 10
VIEWER_SCALE_MAX = 100
VIEWER_SCALE_AVG = (VIEWER_SCALE_MAX - VIEWER_SCALE_MIN) // 2 + VIEWER_SCALE_MIN

DEFAULT_PAGE_IMAGE_WIDTH = 300


@dataclass
class Colors:
    main_hl: str = "#7e71c4"
    main_color: str = "#f1f1f1"

    main_bg: str = "#1a1a1a"
    menubar_bg: str = "#1a1a1a"
    sidebar_bg: str = "#1e1e1e"
    viewer_bg: str = "#0f0f0f"
    edit_bg: str = "#0f0f0f"

    front_cover: str = "#c47f73"
    _extra: str = "#73c47f"


# https://color-helper.com/color-palette-generator/
