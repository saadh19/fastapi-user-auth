from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
<<<<<<< HEAD
    password: str

class LoginUser(BaseModel):
    email: str
=======
>>>>>>> 371b861cd6faf5d004882e57cc49db8e33e88fd3
    password: str