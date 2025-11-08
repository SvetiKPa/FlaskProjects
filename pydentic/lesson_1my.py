from pydantic import BaseModel


class Address(BaseModel):
    id: int
    country: str
    city: str
    street: str
    post_code: int


class User(BaseModel):
    id: int
    name: str
    age: int
    is_active: bool
    address: Address


address_1 = Address(
    id=1,
    country="Germany",
    city="Berlin",
    street="2 Awesome St.",
    post_code=123456
)

vasya = User(
    id=1,
    name="Vasya",
    age=25,
    is_active=True,
    address=address_1
)

print(vasya)

print(vasya.address.street)


json_raw_data = """{
    "name": "Alice",
    "age": 23,
    "email": "alice.j@gmail.com",
    "is_active": true,
    "address": {
        "country": "Germany",
        "city": "Berlin",
        "street": "38 Awesome St.",
        "post_code": "0123"
    }
}"""

from pydantic import ValidationError

try:
    user = User.model_validate_json(json_raw_data)
except ValidationError as err:
    print("Validation Error: ", err )