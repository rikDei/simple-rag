from pydantic import BaseModel


class MonopolySearch(BaseModel):
    user_query: str
