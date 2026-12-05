import os
import uuid
from dataclasses import dataclass

from injector import inject
from openai import OpenAI

from internal.exception import FailException
from internal.schema.app_schema import CompletionReq
from pkg.response import success_json, success_message, validate_error_json
from internal.service import AppService


@inject
@dataclass
class AppHandler:
    """应用控制器"""

    app_service: AppService

    def create_app(self):
        """调用服务创建新的app记录"""
        app = self.app_service.create_app()
        return success_message(f"应用已经成功创建,id为{app.id}")

    def get_app(self, id: uuid.UUID):
        app = self.app_service.get_app(id)
        return success_message(f"应用已经成功获取，名字是{app.name}")

    def update_app(self, id: uuid.UUID):
        app = self.app_service.update_app(id)
        return success_message(f"应用已经成功修改,修改的名字是{app.name}")

    def delete_app(self, id: uuid.UUID):
        app = self.app_service.delete_app(id)
        return success_message(f"应用已经成功删除,删除的名字是{app.name}")

    def completion(self):
        """聊天接口"""
        # 1. 提取从接口中获取到输入,POST
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)

        # query = request.json.get("query")
        # 2. 构建openai客户端，并发起请求
        client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL"),
        )
        # 3. 得到请求响应，然后将openai的响应传递给前端
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL"),
            messages=[
                {"role": "system", "content": "你是openai聊天机器人，请根据用户输入回复对应信息"},
                {"role": "user", "content": req.query.data},
            ],
        )

        content = response.choices[0].message.content

        return success_json(content)

    def ping(self):
        raise FailException("数据未找到")
        # return {"ping": "pong"}
