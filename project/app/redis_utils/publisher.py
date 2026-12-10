import time
from redis_utils.client import redis_client

for pub in range(0, 5):
    time.sleep(0.5)
    redis_client.publish('dota4_news', f'message {pub}')