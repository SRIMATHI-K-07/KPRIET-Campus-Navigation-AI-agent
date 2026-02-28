from fastapi import FastAPI, Request, Form#type:ignore
from fastapi.responses import HTMLResponse#type:ignore
from fastapi.staticfiles import StaticFiles#type:ignore
from fastapi.templating import Jinja2Templates#type:ignore
from navigation import find_path, graph

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "locations": graph.keys(),
        "path": None,
        "selected_start": None,
        "selected_goal": None
    })


@app.post("/navigate", response_class=HTMLResponse)
async def navigate(request: Request, start: str = Form(...), goal: str = Form(...)):
    path = find_path(start, goal)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "locations": graph.keys(),
        "path": path,
        "selected_start": start,
        "selected_goal": goal
    })