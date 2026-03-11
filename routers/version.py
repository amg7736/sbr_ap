from fastapi import APIRouter

from app.dataload import pipe

router = APIRouter(
    prefix='/version',
    tags=['Версия сервиса']
)


@router.get('')
def version():
    return pipe['metadata']
