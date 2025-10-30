from typing import TypedDict

class Person(TypedDict):
    name:str
    age:int


newperson:Person={'name':'Anoop','age':31}

print(newperson)