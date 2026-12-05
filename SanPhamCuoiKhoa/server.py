from datetime import datetime, timedelta, timezone
import jwt
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel

app = FastAPI()

# Keep this secret key safe and never share it in your client app
SECRET_KEY = "change-this-to-a-long-random-secret-string"
ALGORITHM = "HS256"

# Mock database (replace with SQLite, PostgreSQL, etc., in production)
FAKE_USERS_DB = {
    "admin": "1234"
}

class LoginRequest(BaseModel):
    username: str
    password: str

def create_token(username: str) -> str:
    # Token expires in 30 days
    expire = datetime.now(timezone.utc) + timedelta(days=30)
    payload = {"sub": username, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/login")
def login(data: LoginRequest):
    # Verify credentials (use password hashing like bcrypt in real apps)
    if FAKE_USERS_DB.get(data.username) != data.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    token = create_token(data.username)
    return {"access_token": token}

@app.get("/verify")
def verify_token(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    
    token = authorization.split(" ")[1]
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {"status": "valid", "user": payload["sub"]}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
