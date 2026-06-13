import random
import platform
from datetime import datetime

from fastapi import FastAPI, Body, HTTPException
from pydantic import BaseModel
import psutil

app = FastAPI(title="Самостоятельная работа API")

# ну тут модель дял тела запроса
class HelloRequest(BaseModel):
    name: str

# тут короче апи статус
@app.get("/api/status")
async def api_status():
    return {"Статус": "API стартанул"}

# тут апи pc шоб получать сост пк
@app.get("/api/pc")
async def pc_state():
    try:
        # инфо о пк
        os_info = platform.system() + " " + platform.release()
        hostname = platform.node()

        # загрузка проца
        cpu_percent = psutil.cpu_percent(interval=1)

        # память
        mem = psutil.virtual_memory()
        memory_info = {
            "total": mem.total,
            "available": mem.available,
            "used": mem.used,
            "percent": mem.percent
            #мне лень на русском писать
        }

        # диск
        disk = psutil.disk_usage('/')
        disk_info = {
            "total": disk.total,
            "used": disk.used,
            "free": disk.free,
            "percent": disk.percent
        }

        return {
            "время": datetime.now().isoformat(),
            "имя": hostname,
            "операционка": os_info,
            "процессор": cpu_percent,
            "память": memory_info,
            "диск": disk_info
        }
    except ImportError:
        raise HTTPException(status_code=500, detail="psutil module not installed")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# тут рандомное число
@app.get("/api/random-number")
async def random_number():
    num = random.randint(1, 100)
    return {"Рандом число": num}

# а тут привет пишет тебе (я пол часа маялся и если напишешь api/sayhello, то выведет "првиет гость", а если api/sayhello?name=Анна, то "привет анна")
@app.get("/api/sayhello")
async def say_hello(name: str = "Гость"):
    return {"Сообщение": f"Привет, {name}"}