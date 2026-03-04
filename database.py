

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f1f3969e26e0484eb11aa4a38eede675-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI2MTA4ODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiN2Q3LTY4MDEtN2Q5ZC1hNTU1LWUxOGFjNjE4ZThkNyJdfSwicnciOnsibnMiOlsiMDE5Y2I3ZDctNjgwMS03ZDlkLWE1NTUtZTE4YWM2MThlOGQ3Il19fSwicmlkIjoiZTRkOGZkYWEtMDkyMi00MDA1LTljM2EtNDQyMTg0MWRmZmE5In0.RF-JAcvxztuAWiS4dn77OmRsrjgBHxh7v54bcV6_ls9B77E1yUwA5xu0CzV-VGBfqhoa-FJsOv-yudasJKplCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

