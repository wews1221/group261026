"""Basic connection example.
"""

import redis

import settings

r = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
    username=settings.REDIS_USERNAME,
    password=settings.REDIS_PASSWORD,
)

success = r.set('car_model:1', 'porsсhe911')


result = r.get('car_model:1')
print(result)