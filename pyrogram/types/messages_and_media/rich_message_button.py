from typing import Optional

from pyrogram import enums, raw, types
from ..object import Object


class RichMessageButton(Object):
    """A button in a rich message."""

    def __init__(self, text, style=None, url=None, callback_data=None, web_app=None,
                 login_url=None, switch_inline_query=None,
                 switch_inline_query_current_chat=None, switch_inline_query_chosen_chat=None,
                 copy_text=None, disabled=None):
        super().__init__()
        self.text = text
        self.style = style
        self.url = url
        self.callback_data = callback_data
        self.web_app = web_app
        self.login_url = login_url
        self.switch_inline_query = switch_inline_query
        self.switch_inline_query_current_chat = switch_inline_query_current_chat
        self.switch_inline_query_chosen_chat = switch_inline_query_chosen_chat
        self.copy_text = copy_text
        self.disabled = disabled

    @staticmethod
    async def _parse(client, button):
        button_type = button.type
        kwargs = {"text": await types.RichText._parse(client, button.text)}
        if isinstance(button_type, raw.types.InlineButtonTypeDisabled):
            kwargs["disabled"] = types.DisabledButton()
        elif isinstance(button_type, raw.types.InlineButtonTypeCallback):
            kwargs["callback_data"] = button_type.data
        elif isinstance(button_type, raw.types.InlineButtonTypeUrl):
            kwargs["url"] = button_type.url
        elif isinstance(button_type, raw.types.InlineButtonTypeWebView):
            kwargs["web_app"] = types.WebAppInfo(url=button_type.url)
        elif isinstance(button_type, raw.types.InlineButtonTypeCopy):
            kwargs["copy_text"] = types.CopyTextButton(text=button_type.copy_text)
        else:
            kwargs["disabled"] = types.DisabledButton()
        if button.style:
            if button.style.bg_primary:
                kwargs["style"] = "primary"
            elif button.style.bg_danger:
                kwargs["style"] = "danger"
            elif button.style.bg_success:
                kwargs["style"] = "success"
            elif button.style.link:
                kwargs["style"] = "link"
        return RichMessageButton(**kwargs)

    def _style(self):
        if self.style is None:
            return None
        return raw.types.RichButtonStyle(
            bg_primary=self.style == enums.ButtonStyle.PRIMARY or self.style == 'primary',
            bg_danger=self.style == enums.ButtonStyle.DANGER or self.style == 'danger',
            bg_success=self.style == enums.ButtonStyle.SUCCESS or self.style == 'success',
            link=self.style == 'link',
        )

    def write(self, client=None):
        if self.disabled is not None:
            button_type = raw.types.InlineButtonTypeDisabled()
        elif self.callback_data is not None:
            button_type = raw.types.InlineButtonTypeCallback(
                data=self.callback_data.encode() if isinstance(self.callback_data, str) else self.callback_data
            )
        elif self.url is not None:
            button_type = raw.types.InlineButtonTypeUrl(url=self.url)
        elif self.web_app is not None:
            button_type = raw.types.InlineButtonTypeWebView(url=self.web_app.url)
        elif self.copy_text is not None:
            button_type = raw.types.InlineButtonTypeCopy(copy_text=self.copy_text.text)
        elif self.switch_inline_query_current_chat is not None:
            button_type = raw.types.InlineButtonTypeSwitchInline(query=self.switch_inline_query_current_chat, same_peer=True)
        elif self.switch_inline_query is not None:
            button_type = raw.types.InlineButtonTypeSwitchInline(query=self.switch_inline_query)
        else:
            raise ValueError('A RichMessageButton must specify a button action')
        return raw.types.PageButton(
            text=raw.types.TextPlain(text=self.text) if isinstance(self.text, str) else self.text,
            type=button_type,
            style=self._style(),
        )
