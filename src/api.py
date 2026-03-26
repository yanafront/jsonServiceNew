from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from vacancy_normalizer import normalize_vacancy_llm

app = FastAPI(title="Vacancy Normalizer API")


class VacancyRequest(BaseModel):
    vacancy_text: str


@app.post("/normalize")
def normalize_vacancy(request: VacancyRequest) -> dict:
    """
    Принимает текст вакансии, возвращает структурированные данные.
    """
    if not request.vacancy_text or not request.vacancy_text.strip():
        raise HTTPException(status_code=400, detail="vacancy_text не может быть пустым")

    result = normalize_vacancy_llm(request.vacancy_text)
    return result


@app.get("/health")
def health():
    """Проверка доступности сервиса."""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
