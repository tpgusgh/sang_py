# service/user.py
import bcrypt

class UserService:
    encoding: str = "UTF-8"

    def hash_password(self , plain_password: str )-> str:
        hashed_password: bytes = bcrypt.hashpw(
            plain_password.encode(self.encoding),
            salt=bcrypt.gensalt()
        )
        return hashed_password.decode(self.encoding)


from datetime import datetime,timedelta

import bcrypt
from jose import jwt

class UserService:
    encoding: str = "UTF-8"
    secret_key: str = "52d9d8c04441245aeff5c1549209f6b6dc90da43623ec9cf0c786dd726dbe9d1"
    jwt_algorithm: str = "HS256"

    def hash_password(self , plain_password: str )-> str:
        hashed_password: bytes = bcrypt.hashpw(
            plain_password.encode(self.encoding),
            salt=bcrypt.gensalt()
        )
        return hashed_password.decode(self.encoding)

    def verify_password(
            self, plain_password: str, hashed_password: str
    ) -> bool:
        return bcrypt.checkpw(
            plain_password.encode(self.encoding),
            hashed_password.encode(self.encoding)
        )

    def create_jwt(self,username:str) -> str:
        return jwt.encode(
            {
                "sub": username, #unique id
                "exp": datetime.now() + timedelta(days=1),
             },
            self.secret_key,
            algorithm=self.jwt_algorithm
        )
    def decode_jwt(self,access_token:str)->str:
        payloasd: dict = jwt.decode(
            access_token,self.secret_key,algorithms=[self.jwt_algorithm]
        )
        return payloasd["sub"]#username