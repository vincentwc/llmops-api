from dataclasses import field, dataclass
from typing import Any

from flask import jsonify

from .http_code import HttpCode


@dataclass
class Response:
    """基础HTTP接口响应格式"""
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)


def json(data: Response = None):
    """基础响应接口"""
    return jsonify(data), 200


def success_json(data: Any = None):
    """成功响应接口"""
    return json(Response(code=HttpCode.SUCCESS, message="", data=data))


def fail_json(data: Any = None):
    """失败响应接口"""
    return json(Response(code=HttpCode.FAIL, message="", data=data))

def validate_error_json(errors: dict= None):
    """数据验证错误"""
    
