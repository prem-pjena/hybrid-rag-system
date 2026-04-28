from fastapi import FastAPI
from router.chat_router import router

app = FastAPI()
app.include_router(router)