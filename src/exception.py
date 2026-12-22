import sys
from typing import Any


def error_message_detail(error: Exception | str, error_detail: Any) -> str:
    """Return a traceback-based description of an exception."""
    _, _, exc_tb = error_detail.exc_info()

    if exc_tb is None:
        return f"Error occurred: {error}"

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno
    return (
        f"Error occurred in python script name [{file_name}] "
        f"line number [{line_number}] error message [{error}]"
    )


class CustomException(Exception):
    def __init__(self, error_message: Exception | str, error_detail: Any):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail)

    def __str__(self) -> str:
        return self.error_message
    


        