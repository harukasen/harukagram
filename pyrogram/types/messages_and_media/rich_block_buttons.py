from typing import List, Optional
from pyrogram import enums, raw, types
from .rich_block import RichBlock


class RichBlockButtons(RichBlock):
    """A row of buttons in a rich message."""

    def __init__(self, buttons: List["types.RichMessageButton"], align: Optional[str] = None):
        super().__init__()
        self.buttons = buttons
        self.align = align

    @staticmethod
    async def _parse(client, block):
        align = 'left' if block.align_left else 'center' if block.align_center else 'right' if block.align_right else None
        return RichBlockButtons([await types.RichMessageButton._parse(client, b) for b in block.buttons], align)

    def write(self, client=None):
        return raw.types.PageBlockButtonRow(
            buttons=[button.write(client) for button in self.buttons],
            align_left=(self.align == 'left' or self.align == enums.BlockAlignment.LEFT) or None,
            align_center=(self.align == 'center' or self.align == enums.BlockAlignment.CENTER) or None,
            align_right=(self.align == 'right' or self.align == enums.BlockAlignment.RIGHT) or None,
        )
