from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, EmailStr
from enum import Enum
from typing import List, Optional

app = FastAPI(title="Candidate Management API")

class CandidateStatus(str, Enum):
    applied = "applied"
    interview = "interview"
    selected = "selected"
    rejected = "rejected"


class CandidateCreate(BaseModel):
    name: str
    email: EmailStr
    skill: str
    status: CandidateStatus

class StatusUpdate(BaseModel):
    status: CandidateStatus

class CandidateResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    skill: str
    status: CandidateStatus


candidates_db = []
id_counter = 1

@app.exception_handler(404)
async def custom_404_handler(request: Request, exc: HTTPException):
    return {"detail": "Not Found"}


@app.post("/candidates", response_model=CandidateResponse, status_code=201)
def create_candidate(candidate: CandidateCreate):
    global id_counter
    
    
    for existing_candidate in candidates_db:
        if existing_candidate["email"] == candidate.email:
            raise HTTPException(status_code=400, detail="Email already exists")
    
    
    new_candidate = {
        "id": id_counter,
        "name": candidate.name,
        "email": candidate.email,
        "skill": candidate.skill,
        "status": candidate.status
    }
    
    candidates_db.append(new_candidate)
    

    id_counter += 1
    
    return new_candidate

@app.get("/candidates", response_model=List[CandidateResponse], status_code=200)
def get_candidates(status: Optional[str] = None):
    if status is not None:
        return [c for c in candidates_db if c["status"] == status]
    
    return candidates_db

@app.put("/candidates/{candidate_id}/status", response_model=CandidateResponse)
def update_candidate_status(candidate_id: int, status_update: StatusUpdate):
    for candidate in candidates_db:
        if candidate["id"] == candidate_id:
            candidate["status"] = status_update.status
            return candidate
            
    raise HTTPException(status_code=404, detail="Candidate not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
