# src/db.py
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

# create base + database engine
Base = declarative_base()
engine = create_engine('sqlite:///campus.db', echo=False)
Session = sessionmaker(bind=engine)

# ---- Table: Students ----
class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    roll = Column(String, unique=True)
    name = Column(String)
    email = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# ---- Table: Alerts ----
class Alert(Base):
    __tablename__ = 'alerts'
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    type = Column(String)          # e.g. "unknown_face", "uniform_violation"
    roll = Column(String, nullable=True)
    info = Column(Text, nullable=True)
    image_path = Column(String, nullable=True)

# ---- Create the tables if they don't exist ----
Base.metadata.create_all(engine)

# ---- Utility functions ----
def add_student(roll, name, email):
    s = Session()
    student = Student(roll=roll, name=name, email=email)
    s.add(student)
    s.commit()
    s.close()

def list_students():
    s = Session()
    res = s.query(Student).all()
    s.close()
    return res

def log_alert(type_, roll=None, info=None, image_path=None):
    s = Session()
    a = Alert(type=type_, roll=roll, info=info, image_path=image_path)
    s.add(a)
    s.commit()
    s.close()