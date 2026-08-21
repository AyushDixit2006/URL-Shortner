from pydantic import BaseModel, HttpUrl # Pydantic is used by FastAPI for data validation. We want FastAPI to verify that the client actually sends a valid URL. HttpUrl is a Pydantic type specifically designed for validating URLs.


class URLCreate(BaseModel):
    url: HttpUrl            #FastAPI/Pydantic will validate URLs before our business logic receives it.


class URLResponse(BaseModel):
    short_code: str
    short_url: str           #This defines what our /shorten endpoint will return.