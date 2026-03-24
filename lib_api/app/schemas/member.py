from pydantic import BaseModel, ConfigDict, field_validator


class MemberBase(BaseModel):

    name: str
    email: str

    # Validate name
    @field_validator("name")
    @classmethod
    def validate_name(cls, v):

        name = v.strip()

        if not name:
            raise ValueError("Name cannot be empty")

        if len(name) > 150:
            raise ValueError("Name is too long")

        return name

    @field_validator("email")
    @classmethod
    def validate_email_domain(cls, v):

        email = v.strip().lower()
        if not email.endswith("@email.com"):
            raise ValueError(
                "Email must end with '@email.com'"
            )

        return email


class MemberCreate(MemberBase):
    pass


class MemberRead(MemberBase):

    id: int

    model_config = ConfigDict(from_attributes=True)