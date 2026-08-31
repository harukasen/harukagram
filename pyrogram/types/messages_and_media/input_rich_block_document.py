from typing import Optional, Union

from pyrogram import raw

from ..input_content.input_rich_block import _to_rich_text
from .rich_block_document import RichBlockDocument


class InputRichBlockDocument(RichBlockDocument):
    """A document file to include in an outgoing rich message.

    Parameters:
        document_id (``int``):
            Identifier of the document to include.

        caption (``str`` | :obj:`~pyrogram.raw.base.RichText`, *optional*):
            Caption displayed with the document.

        credit (``str`` | :obj:`~pyrogram.raw.base.RichText`, *optional*):
            Citation credit displayed with the caption.
    """

    def __init__(
        self,
        document_id: int,
        caption: Optional[Union[str, "raw.base.RichText"]] = None,
        credit: Optional[Union[str, "raw.base.RichText"]] = None,
        text: Optional[Union[str, "raw.base.RichText"]] = None,
    ):
        super().__init__(document_id=document_id, text=text or caption, credit=credit)

    def write(self, client=None) -> "raw.types.PageBlockDocument":
        """Serialize the document block and its caption."""
        return raw.types.PageBlockDocument(
            document_id=self.document_id,
            caption=raw.types.PageCaption(
                text=_to_rich_text(self.text or ""),
                credit=_to_rich_text(self.credit or ""),
            ),
        )
