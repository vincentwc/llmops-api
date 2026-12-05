import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    TEXT,
    DateTime,
    PrimaryKeyConstraint,
    Index,
    UUID
)

from internal.extension.database_extension import db


class App(db.Model):
    """AI应用基础模型类"""
    __tablename__ = "app"
    __table_args__ = (
        # 主键
        PrimaryKeyConstraint("id", name="pk_app_id"),
        # 索引
        Index("idx_app_account_id", "account_id"),
    )

    id = db.Column(UUID, default=uuid.uuid4, nullable=False)
    account_id = Column(String(255), nullable=False)
    name = Column(String(255), default="", nullable=False)
    icon = Column(String(255), default="", nullable=False)
    description = Column(TEXT, default="", nullable=False)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
