from fastapi import FastAPI,Depends
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
# import json
# import os


Database_url = "mysql+pymysql://root:Ajoy%40678@localhost:3306/system_logs2"
engine = create_engine(Database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class SystemLogDb(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True,index = True)
    device_id = Column(String(50))
    username = Column(String(50))
    cpu_usage = Column(Float)
    ram_usage = Column(Float)
    battery = Column(String(50))
    timestamp = Column(DateTime , default=datetime.now())

Base.metadata.create_all(engine)

app = FastAPI()
#LOG_FILE = "logs.json"


# Define the data structure
class SystemLog(BaseModel):
    device_id: str
    username :str
    cpu_usage: float
    ram_usage: float
    battery: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
# Load logs
# def load_logs():
#     if os.path.exists(LOG_FILE):
#         with open(LOG_FILE, "r") as f:
#             return json.load(f)
#     return []
#
# # Save logs
# def save_log(entry):
#     entry["timestamp"] = datetime.now().isoformat()
#     logs = load_logs()
#     logs.append(entry)
#     with open(LOG_FILE, "w") as f:
#         json.dump(logs, f, indent=2)
#
# @app.post("/logs")
# def add_log(log: SystemLog):
#     save_log(log.model_dump())
#     return {"message": "Log received", "data": log}
#
# @app.get("/logs")
# def get_logs():
#     return load_logs()
@app.post("/logs")
def add_log(log: SystemLog, db: Session = Depends(get_db)):
    log_entry = SystemLogDb(
        device_id=log.device_id,
        username = log.username,
        cpu_usage=log.cpu_usage,
        ram_usage=log.ram_usage,
        battery=log.battery,
    )
    db.add(log_entry)
    db.commit()
    db.refresh(log_entry)
    return {"message": "Log saved", "log_id": log_entry.id}

# Get all logs
@app.get("/logs")
def get_logs(db: Session = Depends(get_db)):
    return db.query(SystemLogDb).all()
