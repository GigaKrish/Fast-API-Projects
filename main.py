from fastapi import FastAPI
app = FastAPI() #"app" is the name of our FastAPI app, it's an instance variable and can be changed"
@app.get("/")
def index():
    return {'data' : {'message': 'Hello World'}}
@app.get("/about")
def about():
    return {'data' : {'message': 'About Page'}}