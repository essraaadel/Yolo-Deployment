from fastapi import FastAPI
from gradio.routes import mount_gradio_app
import gradio as gr

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

# Define a simple Gradio interface
def greet(name):
    return "Hello " + name + "!"

gradio_interface = gr.Interface(fn=greet, inputs="text", outputs="text")

# Mount the Gradio app to a subpath in FastAPI
app = mount_gradio_app(app, gradio_interface, path="/gradio")
