from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ReceptionWidgetAppearanceVariant = typing.Union[
    typing.Literal["tiny", "compact", "full"], typing.Any
]

ReceptionWidgetAppearancePlacement = typing.Union[
    typing.Literal[
        "top-left", "top", "top-right", "bottom-left", "bottom", "bottom-right"
    ],
    typing.Any,
]


class ReceptionWidgetAppearance(BaseModel):
    """How the website widget looks. A null label follows the receptionist's language.

    :param orb_color_1: First color of the widget's orb gradient, as a hex color.
    :type orb_color_1: str
    :param orb_color_2: Second color of the widget's orb gradient, as a hex color.
    :type orb_color_2: str
    :param variant: Widget size, from the smallest ('tiny') to the largest ('full').
    :type variant: ReceptionWidgetAppearanceVariant
    :param placement: Where on the page the widget sits.
    :type placement: ReceptionWidgetAppearancePlacement
    :param dismissible: Whether visitors can close the widget.
    :type dismissible: bool
    :param main_label: Text shown on the widget; null uses the default for the receptionist's language., defaults to None
    :type main_label: str, optional
    :param start_call: Text on the button that starts a call; null uses the default for the receptionist's language., defaults to None
    :type start_call: str, optional
    """

    orb_color_1: str = Field(
        description="First color of the widget's orb gradient, as a hex color."
    )
    orb_color_2: str = Field(
        description="Second color of the widget's orb gradient, as a hex color."
    )
    variant: ReceptionWidgetAppearanceVariant = Field(
        description="Widget size, from the smallest ('tiny') to the largest ('full')."
    )
    placement: ReceptionWidgetAppearancePlacement = Field(
        description="Where on the page the widget sits."
    )
    dismissible: bool = Field(description="Whether visitors can close the widget.")
    main_label: Optional[str] = Field(
        default=None,
        description="Text shown on the widget; null uses the default for the receptionist's language.",
    )
    start_call: Optional[str] = Field(
        default=None,
        description="Text on the button that starts a call; null uses the default for the receptionist's language.",
    )
