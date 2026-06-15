from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/about")
def home():
    return {"about": "this website is about ecommerce"}


@app.get("contact")
def home():
    return {"message": "this is the contact page"}

@app.get("/feedback")
def feedback():
    return {"message": "This is the feedback page."}

@app.get("/services")
def services():
    return {"message": "This is the services page."}

@app.get("/products")
def products():
    return {"message": "This is the products page."}'''





