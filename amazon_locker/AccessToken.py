from datetime import datetime
from Compartment import Compartment

class AccessToken:
    def __init__(self, code:str, expiration:datetime, compartment:Compartment):
        self.code=code
        self.expiration = expiration
        self.compartment = compartment

    def is_expired(self)->bool:
        return datetime.now()>=self.expiration

    def get_compartment(self)->Compartment:
        return self.compartment
    
    def get_code(self)->str:
        return self.code