from fastapi import FastAPI
from pydantic import BaseModel
import agent

app = FastAPI(title="Customer Ops Agent")

class Chat(BaseModel):
    customer: str
    message: str

@app.post("/chat")
def chat(c: Chat): return agent.handle(c.customer, c.message)

@app.post("/approve/{case_id}")
def approve(case_id: str, ok: bool = True): return agent.approve(case_id, ok)

@app.get("/cases")
def cases(): return agent.db.execute("SELECT id,state,customer,args FROM cases").fetchall()

@app.get("/trace")
def trace(): return agent.TRACE[-50:]
