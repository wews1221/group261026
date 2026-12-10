import time
from redis_utils.client import redis_client

subscriber = redis_client.pubsub()
subscriber.subscribe('dota2_news', 'dota3_news')
subscriber.subscribe('news')

for message in subscriber.listen():
    print(message)