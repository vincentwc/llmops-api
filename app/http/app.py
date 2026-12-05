import dotenv
from flask_sqlalchemy import SQLAlchemy
from injector import Injector

from config import Config
from internal.router import Router
from internal.server import Http

from .module import ExtensionModule

# 将env加载到环境变量中
dotenv.load_dotenv()

conf = Config()

injector = Injector([ExtensionModule])

app = Http(__name__, conf=conf, db=injector.get(SQLAlchemy), router=injector.get(Router))


def main() -> None:
    """本地开发入口。生产环境由 WSGI 服务器导入 app，不走这里。"""
    app.run(debug=True)


if __name__ == "__main__":
    main()
