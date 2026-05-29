from fastapi import FastAPI
import requests
app = FastAPI()
@app.get("/fetch-data")
def fetch_data():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    results = response.json()
    return results