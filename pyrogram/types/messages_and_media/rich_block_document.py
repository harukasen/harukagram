from typing import Optional
from pyrogram import raw, types
from .rich_block import RichBlock


class RichBlockDocument(RichBlock):
    """A document file included in a rich message."""

    def __init__(self, document_id: int, text=None, credit=None):
        super().__init__()
        self.document_id, self.text, self.credit = document_id, text, credit

    @staticmethod
    async def _parse(client, block):
        caption = block.caption
        return RichBlockDocument(block.document_id, await types.RichText._parse(client, caption.text), await types.RichText._parse(client, caption.credit))
