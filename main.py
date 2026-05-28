from fastapi import FastAPI


app = FastAPI(title="PreLegal API", version="1.0.0")


@app.get("/hello")
def hello() -> str:
    return "Hello World"


@app.get("/status")
def status() -> str:
    return "Service is running"


@app.get("/version")
def version() -> str:
    return "v1.0.0"
