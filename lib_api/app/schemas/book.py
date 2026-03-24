from pydantic import BaseModel, ConfigDict, field_validator
from typing import Literal


class BookBase(BaseModel):

    title: str
    author: str
    genre: Literal['Fiction','Non-Fiction','Fantasy','Sci-Fi','Memoir']
    isbn: str
    total_copies: int

    @field_validator("title")
    @classmethod
    def title_v(cls, v):
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()

    @field_validator("author")
    @classmethod
    def author_v(cls, v):
        if not v.strip():
            raise ValueError("Author cannot be empty")
        return v.strip()

    @field_validator("isbn")
    @classmethod
    def isbn_v(cls, v):

        isbn = v.strip()
        
        if not isbn:
            raise ValueError("ISBN cannot be empty")
        return isbn

    @field_validator("total_copies")
    @classmethod
    def v_total_copies(cls, v):

        if v < 1:
            raise ValueError("Total copies must be at least 1")

        return v


class BookCreate(BookBase):
    
    pass


class BookUpdate(BookBase):
    pass


class BookRead(BookBase):

    id: int
    available_copies: int

    model_config = ConfigDict(from_attributes=True)