from datetime import datetime, timedelta
import random
from typing import Optional

from amazon_locker import AccessToken, Compartment, Size
from AccessToken import AccessToken
from Compartment import Compartment
from Size import Size

class Locker:
    def __init__(self, compartments:list[Compartment]):
        self.compartments = compartments
        self.access_token_mappings:dict[str, AccessToken] = {}

    def deposit_package(self, size:Size)->str:
        compartment = self.get_available_compartment(size)
        if compartment is None:
            raise Exception(f"No available compartment of size {size}")
        compartment.open()
        compartment.mark_occupied()
        access_token = self.generate_access_token(compartment)
        self.access_token_mappings[access_token.get_code(), access_token]
        return access_token.get_code()

    def get_available_compartment(self, size:Size)->Optional[Compartment]:
        for compartment in self.compartments:
            if not compartment.is_occupied() and compartment.get_size()==size:
                return compartment
        return None
    
    def generate_access_token(self, compartment:Compartment)->AccessToken:
        code = f"{random.randint(0,999999):06d}"
        expiration = datetime.now()+timedelta(days=7)
        return AccessToken(code,expiration,compartment)
    
    def pickup(self, token_code:str)->None:
        if not token_code:
            raise Exception("Invalid access token code")
        access_token = self.access_token_mappings[token_code]
        if access_token is None:
            raise Exception("Invalid access token code")
        elif access_token.is_expired():
            raise Exception("Access token is expired")
        compartment = access_token.get_compartment()
        compartment.open()
        self.clear_deposit(access_token)

    def clear_deposit(self, access_token:AccessToken)->None:
        compartment = access_token.get_compartment()
        compartment.mark_free()
        self.access_token_mappings.pop(access_token.get_code(), None)

    def open_expired_compartents(self)->None:
        for access_token in self.access_token_mappings.values():
            if access_token.is_expired():
                compartment = access_token.get_compartment()
                compartment.open()
    
    