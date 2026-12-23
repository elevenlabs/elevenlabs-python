from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .segmented_json_export_options import SegmentedJsonExportOptions
from .docx_export_options import DocxExportOptions
from .pdf_export_options import PdfExportOptions
from .txt_export_options import TxtExportOptions
from .html_export_options import HtmlExportOptions
from .srt_export_options import SrtExportOptions


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_SegmentedJson(SegmentedJsonExportOptions):
    format: Literal["segmented_json"] = Field(default="segmented_json")


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_Docx(DocxExportOptions):
    format: Literal["docx"] = Field(default="docx")


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_Pdf(PdfExportOptions):
    format: Literal["pdf"] = Field(default="pdf")


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_Txt(TxtExportOptions):
    format: Literal["txt"] = Field(default="txt")


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_Html(HtmlExportOptions):
    format: Literal["html"] = Field(default="html")


# fernMode variant type for a shared-component member of ExportOptions
class ExportOptions_Srt(SrtExportOptions):
    format: Literal["srt"] = Field(default="srt")


# Union type for ExportOptions
# Pydantic selects the member by the value of its "format" field
ExportOptions = Annotated[
    Union[
        ExportOptions_SegmentedJson,
        ExportOptions_Docx,
        ExportOptions_Pdf,
        ExportOptions_Txt,
        ExportOptions_Html,
        ExportOptions_Srt,
    ],
    Field(discriminator="format"),
]
# TypeAdapter for runtime validation of ExportOptions
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ExportOptions_adapter: TypeAdapter[Any] = TypeAdapter(ExportOptions)
