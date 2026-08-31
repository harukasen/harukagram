from typing import Optional, Union

from pyrogram import raw, types

from ..input_content.input_rich_block import _to_rich_text
from .rich_block import RichBlock


class InputRichBlockExpandableBlockQuotation(RichBlock):
    """A collapsed block quotation for a rich message.

    Parameters:
        text (``str`` | :obj:`~pyrogram.raw.base.RichText`):
            Content of the block quotation.

        credit (``str`` | :obj:`~pyrogram.raw.base.RichText`, *optional*):
            Credit or citation source displayed with the quotation.
    """

    def __init__(
        self,
        text: Union[str, "raw.base.RichText"],
        credit: Optional[Union[str, "raw.base.RichText"]] = None,
    ):
        super().__init__()
        self.text = text
        self.credit = credit

    def write(self, client=None) -> "raw.types.PageBlockBlockquote":
        """Serialize the quotation as a collapsed MTProto blockquote."""
        return raw.types.PageBlockBlockquote(
            text=_to_rich_text(self.text),
            caption=_to_rich_text(self.credit or ""),
            collapsed=True,
        )

    @staticmethod
    async def _parse(client, block):
        """Parse a raw collapsed blockquote into an input quotation."""
        return InputRichBlockExpandableBlockQuotation(
            text=await types.RichText._parse(client, block.text),
            credit=await types.RichText._parse(client, block.caption),
        )
