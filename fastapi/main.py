from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Meng Channorith e20221388"}

@app.post("/")
async def root(name: str, age: int):
    return {"message": f"Hello {name}, you are {age} years old."}