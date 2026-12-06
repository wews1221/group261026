import time
from operator import truediv

import jwt
import datetime

JWT_SECRET = 'lkjdfjhbfgbklf565555555555555555555555555555555555gbkhjklhkjfgbhkjhkh'
ALGORITHM = "HS512"


now = datetime.datetime.now(datetime.UTC)

payload = {
    "sub": "drghhhhhhhhhhrfgh@gmail.com",
    "iat": now,
    "exp": now + datetime.timedelta(seconds=1000),

    "user_name": "Stepan",
    'age': '16',
    'human': True
}


encode_token = jwt.encode(
    payload=payload,
    key='JWT_SECRET',
    algorithm=ALGORITHM,
)

time.sleep(12)

print(encode_token)

fake_secret = 'kfdhgkjdh'
decode_data = jwt.decode(
    jwt=encode_token,
    key=JWT_SECRET,
    algorithms=[ALGORITHM]
)

print(decode_data)