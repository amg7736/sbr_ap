import time

import pandas as pd
from fastapi import APIRouter

from app.dataload import pipe, samples
from schemas.prediction import Prediction
from schemas.request import Request

router = APIRouter(
    prefix='/predict',
    tags=['Получение предсказания']
)


def get_random_request() -> Request:
    """
    Функция возвращает случайно выбранную запись из датафрейма
    с набором из части записей обучающей выборки.
    """
    return Request(**samples.sample().to_dict(orient='records')[0])


def predict(request: Request) -> Prediction:
    start_time = time.time()
    request_dict = request.model_dump()
    X = pd.DataFrame.from_dict([request_dict])
    y = pipe['model'].predict(X)
    prediction = {
        'comment': 'Предсказание совершения пользователем целевого действия на основании следующих входных данных',
        'request': request_dict,
        'prediction': y[0],
        'time_duration': round(time.time() - start_time, 3),
    }
    return Prediction(**prediction)


@router.get('')
def random_input_data_predict():
    """
    Функция возвращает предсказание на основе случайно выбранной записи
    из датафрейма с набором из части записей обучающей выборки.
    """
    return predict(get_random_request())


@router.post('', response_model=Prediction)
def manual_input_data_predict(request: Request = get_random_request()):
    """
    Функция возвращает предсказание на основе вручную введенных данных.
    Шаблон с данными заполняется при старте сервиса случайной записью из датафрейма
    с набором из части записей обучающей выборки.
    """
    return predict(request)
