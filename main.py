from fastapi import FastAPI
from routes.product_route import router
from fastapi.middleware.cors import CORSMiddleware
from routes.auth_route import router as auth_router




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

app.include_router(auth_router)
app.include_router(router)



@app.get("/")
def home():

    return {
        "message": "Application Started"
    }
