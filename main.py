import os
import sys



sys.path.insert(0,os.path.abspath("libs"))



from fastapi import FastAPI,Request,Form
from fastapi.responses import FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from services.ielts_generator import ielts_material_yaratish

app=FastAPI()


#CSS fayllar turgan 'static'papkasini ulaymiz:
app.mount("/static", StaticFiles(directory="static"), name="static")

templates=Jinja2Templates(directory="templates")

@app.get("/")
def bosh_sahifa(request:Request):
    return templates.TemplateResponse(request=request,name="index.html")


@app.post("/generate")
def material_chiqarish(
    bolim:str=Form(...),mavzu:str = Form(...),daraja: str=Form(...)
):
    fayl_yoli=ielts_material_yaratish(bolim,mavzu,daraja)
    return FileResponse(
    path=fayl_yoli,
    filename=f"IELTS_{bolim}_{mavzu}.docx",
    media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.presentation",
    )



















































































