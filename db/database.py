from sqlalchemy import create_engine, Column, String, Float, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()
engine = create_engine("sqlite:///jobs.db")
Session = sessionmaker(bind=engine)

class Job(Base):
    __tablename__ = "jobs"
    id            = Column(String, primary_key=True)  # hash of title+company+date
    title         = Column(String)
    company       = Column(String)
    location      = Column(String)
    posted_date   = Column(String)
    source        = Column(String)   # "linkedin" or "google_jobs"
    url           = Column(String)
    description   = Column(Text)
    company_info  = Column(Text)     # fetched background
    alignment_score = Column(Float, default=0.0)
    scraped_at    = Column(DateTime, default=datetime.datetime.utcnow)

Base.metadata.create_all(engine)


def save_jobs(jobs: list):
    session = Session()
    new_count = 0
    for job in jobs:
        if not session.get(Job, job["id"]):   # duplicate check by hash ID
            session.add(Job(**job))
            new_count += 1
    session.commit()
    session.close()
    return new_count

def get_all_jobs():
    session = Session()
    jobs = session.query(Job).all()
    session.close()
    return jobs
