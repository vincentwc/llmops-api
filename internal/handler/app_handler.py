import os

from flask import request, jsonify
from openai import OpenAI
from internal.schema.app_schema import CompletionReq
from pkg.response import Response
from pkg.response import HttpCode


class AppHandler:
    """应用控制器"""

    def completion(self):
        """聊天接口"""
        # 1. 提取从接口中获取到输入,POST
        req = CompletionReq()
        if not req.validate():
            return req.errors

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

        resp = Response(code=HttpCode.SUCCESS, message="", data={"content": content})
        return jsonify(resp), 200

    def ping(self):
        return {"ping": "pong"}
