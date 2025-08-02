from kafka import KafkaConsumer
import json

KAFKA_TOPIC = "tweets"
KAFKA_SERVER = "localhost:9092"

def main():
    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_SERVER,
        value_deserializer=lambda m: json.loads(m.decode("utf-8"))
    )

    print("📥 Listening for tweets...")
    for msg in consumer:
        tweet = msg.value
        print("----------------------")
        print(f"Recevied tweet {tweet.get('text', '')}")

if __name__ == "__main__":
    main()
