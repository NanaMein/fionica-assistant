from typing import TypedDict



class UserModel(TypedDict):
    username: str
    email: str
    hash_password: str
    date_created: str