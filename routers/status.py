from fastapi import APIRouter

router = APIRouter(
    prefix='/status',
    tags=['Статус работы сервиса']
)


@router.get('')
def status():
    return 'Сервис работает'
