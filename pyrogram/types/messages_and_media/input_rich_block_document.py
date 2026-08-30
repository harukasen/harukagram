from pyrogram import raw, types
from .rich_block_document import RichBlockDocument


class InputRichBlockDocument(RichBlockDocument):
    """A document file to include in an outgoing rich message."""

    def write(self, client=None):
        caption = raw.types.PageCaption(
            text=raw.types.TextPlain(text=self.text) if isinstance(self.text, str) else self.text,
            credit=raw.types.TextPlain(text=self.credit) if isinstance(self.credit, str) else self.credit,
        )
        return raw.types.PageBlockDocument(document_id=self.document_id, caption=caption)
