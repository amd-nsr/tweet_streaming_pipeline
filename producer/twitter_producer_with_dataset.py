import json
import time
import csv
from kafka import KafkaProducer

KAFKA_TOPIC = "tweets"
KAFKA_SERVER = "localhost:9092"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_SERVER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

with open("/home/nsr/Tech/Datascince/Projects/tweet_streaming_pipeline/datasets/tweets.json") as f:
    for line in f:
        tweet = json.loads(line)
        producer.send("tweets", tweet)
        print("Sent:", tweet.get("text", ""))
        time.sleep(1)

