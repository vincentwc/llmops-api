import os
from typing import Any

from .default_config import DEFAULT_CONFIG


def _get_env(key: str) -> Any:
    """从环境变量中获取配置项，如果获取不到则返回默认值"""
    return os.getenv(key, DEFAULT_CONFIG.get(key))


def _get_int_env(key: str) -> int:
    """从环境变量中获取整型配置项，如果获取不到则返回默认值"""
    return int(_get_env(key))


def _get_bool_env(key: str) -> bool:
    """从环境变量中获取布尔类型的配置项，如果找不到则返回默认值"""
    value = _get_env(key)
    if isinstance(value, bool):
        return value
    if value is None:
        return False
    return str(value).lower() == "true"


class Config:

    def __init__(self):
        # 关闭wtf的csrf保护
        self.WTF_CSRF_ENABLED = _get_bool_env("WTF_CSRF_ENABLED")

        # 配置数据库配置
        self.SQLALCHEMY_DATABASE_URI = _get_env("SQLALCHEMY_DATABASE_URI")
        self.SQLALCHEMY_ENGINE_OPTIONS = {
            "pool_size": _get_int_env("SQLALCHEMY_POOL_SIZE"),
            "pool_recycle": _get_int_env("SQLALCHEMY_POOL_RECYCLE"),
        }
        self.SQLALCHEMY_ECHO = _get_bool_env("SQLALCHEMY_ECHO")
