from pydantic import BaseModel ,EmailStr,Field
from typing import Optional





class Student(BaseModel):
    name:str='Amnoop'
    age:Optional[int]=None
    email:EmailStr
    cgpa:float =Field(gt=0,lt=10,description="Decimal value representing the Cgpa of the student")



new_student={'age':'32','email':'test@email.com','cgpa':9}


new_student1=Student(**new_student)

print(dict(new_student1.model_dump_json()))