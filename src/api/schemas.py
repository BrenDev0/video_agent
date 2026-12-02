from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiSchemaBase(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        serialize_by_alias=True,
        str_min_length=1,
        alias_generator=to_camel,
        extra="forbid"
    )


