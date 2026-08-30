from typing import Optional
from pyrogram import raw, types
from .rich_block import RichBlock


class RichBlockExpandableBlockQuotation(RichBlock):
    """An expandable or collapsed block quotation."""

    def __init__(self, text: "types.RichText", caption: "types.RichText", collapsed: Optional[bool] = None):
        super().__init__()
        self.text, self.caption, self.collapsed = text, caption, collapsed

    @staticmethod
    async def _parse(client, block):
        return RichBlockExpandableBlockQuotation(
            await types.RichText._parse(client, block.text),
            await types.RichText._parse(client, block.caption), block.collapsed)

    def write(self, client=None):
        return raw.types.PageBlockBlockquote(
            text=raw.types.TextPlain(text=self.text) if isinstance(self.text, str) else self.text,
            caption=raw.types.TextPlain(text=self.caption) if isinstance(self.caption, str) else self.caption,
            collapsed=self.collapsed)
