# 应用默认配置项
DEFAULT_CONFIG = {
    # wtf
    "WTF_CSRF_ENABLED": False,
    # SQLALCHEMY默认配置
    "SQLALCHEMY_DATABASE_URI": "postgresql+psycopg2://root:pg%40Devspace!@127.0.0.1:5432/llmops?client_encoding=utf8",
    "SQLALCHEMY_POOL_SIZE": 30,
    "SQLALCHEMY_POOL_RECYCLE": 3600,
    "SQLALCHEMY_ECHO": True
}
