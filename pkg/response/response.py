from dataclasses import field
from typing import Any

from .http_code import HttpCode


class Response:
    """基础HTTP接口响应格式"""
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)
