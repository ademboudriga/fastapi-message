
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Message à afficher
MESSAGE = "Bonjour ! Bienvenue sur mon site FastAPI."

templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"message": MESSAGE}
    )
