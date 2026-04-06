

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0cc69c9760a74b1391369e8044ef6785-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NzU2NTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2Mjk4LTVhMDEtNzZlZC04YjI0LTZkNjUxMzUxMjk4OSJdfSwicnciOnsibnMiOlsiMDE5ZDYyOTgtNWEwMS03NmVkLThiMjQtNmQ2NTEzNTEyOTg5Il19fSwicmlkIjoiZjBlYTIwMDMtNDQ1NS00ODYwLTg2ZTAtZDBiM2FmMjI1YjdjIn0.C-OIFlJS8EA34uSYv9-K8ApJxOYqZZrDpBy6lWWseGlGKfrNfoFBfTBCfAh7LfP51Ih7JbnZd63rzahVNBeQDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

