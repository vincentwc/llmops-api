import os

from flask import request
from openai import OpenAI
from openai.types.responses import response


class AppHandler:
    """应用控制器"""

    def completion(self):
        """聊天接口"""
        # 1. 提取从接口中获取到输入
        query = request.json.get("query")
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
                {"role": "user", "content": query},
            ],
        )

        content = response.choices[0].message.content

        return content


    def ping(self):
        return {"ping": "pong"}
