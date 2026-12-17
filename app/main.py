from fastapi import FastAPI

#from app.database import Base, engine

from app.models.book import Book
from app.models.member import Member
from app.models.borrowing import Borrowing

from app.routers import book_router
from app.routers import member_router
from app.routers import borrowing_router

from fastapi.middleware.cors import CORSMiddleware


#Base.metadata.create_all(bind=engine)


app = FastAPI(title="Library Book Borrowing System")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500","http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(book_router.router)
app.include_router(member_router.router)
app.include_router(borrowing_router.router)


@app.get("/")
def home():
    return {"message": "Library Book Borrowing System"}