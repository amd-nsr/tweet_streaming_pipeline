import os
import requests
import json
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()
BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
KAFKA_TOPIC = "tweets"
KAFKA_SERVER = "localhost:9092"

def get_headers():
    return {"Authorization": f"Bearer {BEARER_TOKEN}"}

def stream_tweets():
    url = "https://api.twitter.com/2/tweets/search/stream"
    response = requests.get(url, headers=get_headers(), stream=True)
    for line in response.iter_lines():
        if line:
            yield json.loads(line)

def main():
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_SERVER,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

    print("📤 Sending tweets to Kafka...")
    for tweet in stream_tweets():
        producer.send(KAFKA_TOPIC, tweet)
        print("Sent:", tweet.get('data', {}).get('text', ''))

if __name__ == "__main__":
    main()
