from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/health")
def health():
    return {"status": "healthy"}
<<<<<<< HEAD
printf("hello")
=======
>>>>>>> 44b792d (print remove)
