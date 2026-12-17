
from fastapi import FastAPI

from app.routers import book_router
from app.routers import member_router
from app.routers import borrowing_router


app = FastAPI(title="Library Book Borrowing System")

app.include_router(book_router.router)
app.include_router(member_router.router)
app.include_router(borrowing_router.router)


@app.get("/")
def home():
    return {"message": "Library Book Borrowing System"}
