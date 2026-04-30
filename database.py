

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-10a5c2eeeb4c46a5bf018318241e4745-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM5Mjc0MzUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwNjUwLTc1MDEtNzJiYS1iMWZlLWU3MTEyYTgzZjk0MCJdfSwicnciOnsibnMiOlsiMDE5ZDA2NTAtNzUwMS03MmJhLWIxZmUtZTcxMTJhODNmOTQwIl19fSwicmlkIjoiYTI4NjMyMzItMGMwNy00Mzk1LWJhYmMtZTIwM2IwM2YzZmNlIn0.oKefqyKCopbVfq92V_PWrzcDeceXdhuxbqBAlk_NuPpfWe3971HPiqPH_hfV2USguVaCDLDctgzhY1pErDrNDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

