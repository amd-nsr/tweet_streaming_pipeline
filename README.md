# 🐦 Real-Time Tweet Streaming Pipeline with Kafka

This project demonstrates a real-time data pipeline that streams tweets through Apache Kafka and processes them with Python. It's designed to be a basic but functional foundation for learning Kafka, real-time data ingestion, and data engineering workflows.

---

## 📦 Project Structure

```
tweet-streaming-kafka/
├── kafka/
│   └── docker-compose.yml       # Kafka & Zookeeper setup
├── producer/
│   └── tweet_producer.py        # Python script to produce fake or real tweets
├── consumer/
│   └── tweet_consumer.py        # Python script to consume tweets
├── data/
│   └── tweets.csv               # Optional CSV with sample tweet data
├── requirements.txt             # Python dependencies
└── README.md
```

---

## ⚙️ Technologies Used

- 🐘 **Apache Kafka** (via Docker)
- 🐍 **Python 3**
- 🔌 **Kafka-Python**
- 📦 **Docker & Docker Compose**

---

## 🚀 Getting Started

### 1. Clone the Repo

```bash
git clone https://github.com/your-username/tweet-streaming-kafka.git
cd tweet-streaming-kafka
```

### 2. Start Kafka + Zookeeper

```bash
cd kafka
docker-compose up -d
```

Check containers:

```bash
docker ps
```

### 3. Create Kafka Topic

```bash
docker exec -it kafka-kafka-1 kafka-topics \
  --create --topic tweets \
  --bootstrap-server localhost:9092 \
  --partitions 1 --replication-factor 1
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the Tweet Producer

```bash
cd producer
python tweet_producer.py
```

This will send simulated tweets to the `tweets` Kafka topic.

### 6. Start the Tweet Consumer

```bash
cd consumer
python tweet_consumer.py
```

This will consume and print tweets in real time.

---

## 🧪 Optional: Use Real Tweets via Twitter API

- Create a [Twitter Developer Account](https://developer.twitter.com/)
- Get API Keys & Bearer Token
- Use Tweepy in `tweet_producer.py` instead of fake data

---

## 📁 Sample `requirements.txt`

```
kafka-python
tweepy   # optional, for real tweets
pandas   # optional, for CSV-based producer
```

---

## 🧼 Stop & Clean Up

```bash
docker-compose down -v
```

---

## 🧠 Next Steps

- Stream tweets into a database (MongoDB, PostgreSQL)
- Visualize in real time using Dash, Streamlit, or Grafana
- Apply NLP (sentiment analysis, entity extraction)
- Integrate with Apache Spark or Flink

---

## 📄 License

MIT License

---

## 🙋‍♂️ Questions?

Open an issue or ping me on GitHub!
