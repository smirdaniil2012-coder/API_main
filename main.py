#uvicorn api.main:app --reload
import json
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse

from database.requests import set_info_uuid

app = FastAPI()

return_text = "I3Byb2ZpbGUtdGl0bGU6IEBkZmhnc2RfYm90CiNwcm9maWxlLXdlYi1wYWdlLXVybDogaHR0cHM6Ly90Lm1lL2RmaGdzZF9ib3QKI3N1cHBvcnQtdXJsOiBodHRwczovL3QubWUvZGZoZ3NkX2JvdAp2bGVzczovL2R1bW15QDAuMC4wLjA6MT9zZWN1cml0eT1ub25lJmVuY3J5cHRpb249bm9uZSZoZWFkZXJUeXBlPW5vbmUmdHlwZT10Y3AjJUQwJUEzJUQxJTgxJUQwJUJGJUQwJUI1JUQxJTg4JUQwJUJEJUQwJUJFJTIwJUQwJUJGJUQxJTgwJUQwJUI4JUQwJUJDJUQwJUI1JUQwJUJEJUQwJUI1JUQwJUJEJUQwJUJF"
VERCEL_PREFIXES = ("x-vercel-", "x-forwarded-", "forwarded")
VERCEL_EXACT = {"x-real-ip", "x-matched-path", "x-invoke-path", "x-invoke-query", "accept", "x-min-bytecode-size", "x-max-bytecode-size"}

def get_clean_headers(request: Request) -> dict:
    clean = {}
    for key, value in request.headers.items():
        k_lower = key.lower()
        if not k_lower.startswith(VERCEL_PREFIXES) and k_lower not in VERCEL_EXACT:
            clean[key] = value
    return clean


@app.get("/{base}", response_class=PlainTextResponse)
async def save_headers(base: str, request: Request):
    head = get_clean_headers(request)

    try:
        head.pop("host")
    except KeyError:
        pass

    set_user_info = await set_info_uuid(base, json.dumps(head))

    if set_user_info:
        return PlainTextResponse(return_text, 200)
    else:
        return PlainTextResponse("Not found", 404)
