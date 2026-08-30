from typing import Optional, Union
from ..object import Object


class EphemeralMessageParameters(Object):
    """Parameters for a message visible only to one receiver."""

    def __init__(self, receiver_user_id: Optional[Union[int, str]] = None,
                 callback_query_id: Optional[str] = None,
                 replace_callback_query_message: Optional[bool] = None):
        super().__init__()
        self.receiver_user_id = receiver_user_id
        self.callback_query_id = callback_query_id
        self.replace_callback_query_message = replace_callback_query_message
