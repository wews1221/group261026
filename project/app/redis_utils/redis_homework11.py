from os import name

import redis
import settings

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
    username=settings.REDIS_USERNAME,
    password=settings.REDIS_PASSWORD,
)

'''STRING'''
shop = redis_client.set(name='shop:name', value='My Online Shop')
shop_status = redis_client.set(name='shop:status', value='active', ex=60)

result = redis_client.get('shop:name' 'shop:status')


'''LIST'''
redis_client.lpush('shop:products', 'Laptop')
redis_client.rpush('shop:products', 'Phone')
redis_client.lpush('shop:products', 'Headphones')
redis_client.expire('shop:products', 300)

redis_client.lrange('shop:products', 0, -1)


'''DICT'''
laptop = {'name': 'Laptop', 'price': 35000, 'quantity': 5}
redis_client.hset('product:laptop', mapping=laptop)
redis_client.hset('product:laptop', 'price', 3700)
redis_client.hgetall('product:laptop')
# result1 = redis_client.hget('product:laptop', 'price')
# print(result1)


'''COUNTERS'''
redis_client.incr('shop:visitors', 1)
redis_client.incrby('shop:visitors', 100)
visitors = redis_client.get('shop:visitors')
print(visitors)


'''DELETE'''
redis_client.delete('shop:status', 'shop:products')