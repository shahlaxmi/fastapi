"""
OAuth2 + JWT in FastAPI — minimal working demo
================================================
Run: uvicorn auth_demo:app --reload
Then open http://127.0.0.1:8000/docs and click "Authorize"

THE FLOW (this is the whole thing, everything else is detail):

  1. POST /token  with username+password  ->  server checks them  ->  returns a JWT
  2. Every protected request sends that JWT in the header:
         Authorization: Bearer <token>
  3. Server decodes+verifies the JWT (no database lookup needed for this step!)
     and knows who you are.

That's it. Steps 4 onward below is just implementation detail of these 3 steps.
"""
from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# ---------------------------------------------------------------------------
# 1. CONFIG — in a real project these live in .env, never hardcoded like this
# ---------------------------------------------------------------------------
SECRET_KEY = "a-very-secret-key-only-the-server-knows"  # generate with: openssl rand -hex 32
ALGORITHM = "HS256"                # HS256 = one secret key signs AND verifies
ACCESS_TOKEN_EXPIRE_MINUTES = 30   # tokens should always expire

app = FastAPI(title="OAuth2 + JWT demo")

# ---------------------------------------------------------------------------
# 2. FAKE "DATABASE" — replace with your real SQLAlemy User table.
#    Note: we NEVER store the plain password, only its bcrypt hash.
# ---------------------------------------------------------------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

fake_users_db = {
    "aashutosh": {
        "username": "aashutosh",
        "full_name": "Aashutosh Gupta",
        # this is the bcrypt hash of the plaintext password "secret123"
        "hashed_password": pwd_context.hash("secret123"),
        "disabled": False,
    }
}


# ---------------------------------------------------------------------------
# 3. PYDANTIC MODELS — just typed shapes for request/response bodies
# ---------------------------------------------------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str  # always "bearer"


class User(BaseModel):
    username: str
    full_name: str | None = None
    disabled: bool | None = None


# ---------------------------------------------------------------------------
# 4. PASSWORD HELPERS
# ---------------------------------------------------------------------------
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def authenticate_user(username: str, password: str):
    user = fake_users_db.get(username)
    if not user:
        return None
    if not verify_password(password, user["hashed_password"]):
        return None
    return user


# ---------------------------------------------------------------------------
# 5. JWT HELPERS — creating and reading the "ID card"
# ---------------------------------------------------------------------------
def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    # jwt.encode does: base64(header) + "." + base64(payload) + "." + signature
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# ---------------------------------------------------------------------------
# 6. THE SCHEME — this just tells FastAPI "look for a Bearer token in the
#    Authorization header, and if there isn't one, auto-reject with 401".
#    tokenUrl points Swagger UI's "Authorize" button at your login endpoint.
#    NOTE: this line does NOT validate anything by itself — it's a locator.
# ---------------------------------------------------------------------------
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """This dependency is what actually protects a route. FastAPI runs it
    before your endpoint function, extracts the token (via oauth2_scheme),
    decodes it, and either returns a User or raises 401."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")  # "sub" = subject = whose token is this
        if username is None:
            raise credentials_exception
    except JWTError:
        # signature invalid, OR token expired, OR token malformed — all land here
        raise credentials_exception

    user = fake_users_db.get(username)
    if user is None:
        raise credentials_exception
    return User(**user)


# ---------------------------------------------------------------------------
# 7. ROUTES
# ---------------------------------------------------------------------------
@app.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """This is step 1 of the flow: swap username+password for a JWT.
    OAuth2PasswordRequestForm expects form data (not JSON!) with fields
    'username' and 'password' — that's an OAuth2 spec requirement, not
    a FastAPI choice."""
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user["username"]})
    return Token(access_token=access_token, token_type="bearer")


@app.get("/users/me", response_model=User)
async def read_current_user(current_user: User = Depends(get_current_user)):
    """This is step 2+3: a protected route. Depends(get_current_user) is the
    ONLY line of auth logic you need to write per route — everything else
    is shared/reusable."""
    return current_user


@app.get("/public")
async def public_route():
    """No Depends() here — anyone can call this, no token needed."""
    return {"message": "this route needs no login"}