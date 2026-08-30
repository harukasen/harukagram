from typing import Optional
from pyrogram import raw, types
from .rich_text import RichText


class RichTextButton(RichText):
    """A button rich-text entity."""

    def __init__(self, button: "types.RichMessageButton"):
        super().__init__()
        self.button = button

    @staticmethod
    async def _parse(client, text):
        return RichTextButton(button=await types.RichMessageButton._parse(client, text))

    def write(self, client=None):
        button = self.button.write(client)
        return raw.types.TextButton(text=button.text, type=button.type, style=button.style)
