import os

from flask import Flask

from internal.router import Router
from config import Config
from internal.exception import CustomException
from pkg.response import json, HttpCode, Response
from flask_sqlalchemy import SQLAlchemy
from internal.model import App


class Http(Flask):
    """Http服务引擎"""

    def __init__(self, *args, conf: Config, db: SQLAlchemy, router: Router, **kwargs):
        # 1. 调用父类构造函数初始化
        super().__init__(*args, **kwargs)

        # 2. 初始化应用配置
        self.config.from_object(conf)

        # 3. 注册绑定异常错误处理
        self.register_error_handler(Exception, self._register_error_handler)

        # 4. 初始化flask扩展
        db.init_app(self)
        with self.app_context():
            _ = App()
            db.create_all()

        # 5. 注册应用路由
        router.register_router(self)

    def _register_error_handler(self, error: Exception):
        # 1. 异常信息是不是我们自定义异常
        if isinstance(error, CustomException):
            # 自定义异常
            return json(Response(
                code=error.code,
                message=error.message,
                data=error.data,
            ))
        if os.getenv("FLASK_ENV") == "development":
            raise error
        else:
            return json(Response(
                code=HttpCode.FAIL,
                message=str(error),
                data={}
            ))
