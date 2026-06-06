from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from database import Base
import datetime

class BotConfig(Base):
    __tablename__ = "bot_config"
    id = Column(Integer, primary_key=True, index=True)
    bot_token = Column(String, unique=True)
    bot_name = Column(String)
    group_id = Column(String)
    welcome_enabled = Column(Boolean, default=True)
    welcome_message = Column(Text, default="欢迎新成员！")
    verify_enabled = Column(Boolean, default=True)
    score_enabled = Column(Boolean, default=True)
    score_rule = Column(String, default="签到+1分")
    button_enabled = Column(Boolean, default=True)
    button_text = Column(String, default="点击底部按钮")
    button_content = Column(Text, default="点击底部按钮可以打开更多功能")
    updated_at = Column(DateTime, default=datetime.datetime.utcnow)