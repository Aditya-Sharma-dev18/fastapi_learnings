from fastapi import Request
import fastapi
from fastapi.responses import JSONResponse
from fastapi import FastAPI


app=fastapi()

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Process-Time"] = str(1.0)
    return response

app.middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)