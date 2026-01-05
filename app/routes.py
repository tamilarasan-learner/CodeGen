from fastapi import APIRouter

from app.services import generate_code

router = APIRouter()


@router.get("/generate")
def gen_code():
    return generate_code()
