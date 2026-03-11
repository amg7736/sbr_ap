from fastapi import FastAPI

from routers import predict
from routers import status
from routers import version

app = FastAPI(
    title='Сервис предсказания совершения целевого действия для СберАвтоподписка',
    description='Финальная работа курса "Введение в Data Science".\n'
                'Автор: AMG',
    version='1',
    docs_url='/',
)

app.include_router(predict.router)
app.include_router(status.router)
app.include_router(version.router)
