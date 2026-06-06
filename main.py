from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import BotConfig
import datetime
import os

# ★★★ 关键步骤：创建数据库表 ★★★
# 这句话必须在程序启动时执行，否则数据库里的表不会自动生成。
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ===== 服务前端页面 =====
@app.get("/")
async def serve_index():
    frontend_path = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'index.html')
    if os.path.exists(frontend_path):
        return FileResponse(frontend_path)
    return {"error": "index.html not found"}

# ===== 读取配置 =====
@app.get("/api/config")
def get_config(db: Session = Depends(get_db)):
    config = db.query(BotConfig).first()
    if not config:
        config = BotConfig(
            bot_token="你的Token",
            bot_name="我的机器人",
            group_id="-100123456789",
            welcome_message="欢迎新成员！",
            button_content="点击底部按钮可以打开更多功能"
        )
        db.add(config)
        db.commit()
        db.refresh(config)
    return config

# ===== 保存配置 =====
@app.post("/api/config")
def update_config(config_data: dict, db: Session = Depends(get_db)):
    config = db.query(BotConfig).first()
    if not config:
        config = BotConfig()
        db.add(config)
    for key, value in config_data.items():
        if hasattr(config, key):
            setattr(config, key, value)
    config.updated_at = datetime.datetime.utcnow()
    db.commit()
    db.refresh(config)
    return {"status": "success", "config": config}