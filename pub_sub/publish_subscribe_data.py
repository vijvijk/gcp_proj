import os
import json
from google.cloud import pubsub_v1
from dotenv import load_dotenv
from google.api_core.exceptions import AlreadyExists

load_dotenv()


service_account_json_path = os.environ["GCP_SERVICE_ACCOUNT_PATH"]
#project_id = os.environ["GCP_PROJECT_ID"]

#topic_name = os.environ["TOPIC_NAME"]
#subscritpion_name = os.environ["SUBSCRIPTION_NAME"]


# 1. Configuration (Replace with your actual project ID)
PROJECT_ID = os.environ["GCP_PROJECT_ID"]
TOPIC_ID = os.environ["TOPIC_NAME"]
SUBSCRIPTION_ID = os.environ["SUBSCRIPTION_NAME"]

# Initialize clients
#publisher = pubsub_v1.PublisherClient()
#subscriber = pubsub_v1.SubscriberClient()

publisher = pubsub_v1.PublisherClient.from_service_account_file(service_account_json_path)
subscriber = pubsub_v1.SubscriberClient.from_service_account_file(service_account_json_path)

# Generate fully qualified paths required by Google Cloud
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)
subscription_path = subscriber.subscription_path(PROJECT_ID, SUBSCRIPTION_ID)

def setup_pubsub():
    """Creates a topic and subscription if they don't exist."""
    try:
        publisher.create_topic(request={"name": topic_path})
        print(f"Topic created: {topic_path}")
    except Exception:
        print(f"Topic already exists or couldn't be created.")

    try:
        subscriber.create_subscription(request={"name": subscription_path, "topic": topic_path})
        print(f"Subscription created: {subscription_path}")
    except Exception:
        print(f"Subscription already exists or couldn't be created.")

def publish_message(data_str):
    """Publishes a text message to the topic."""
    # Data sent through Pub/Sub must be a byte string
    data = data_str.encode("utf-8")
    
    print(f"Publishing message: {data_str}")
    future = publisher.publish(topic_path, data)
    
    # Block until the message is successfully acknowledged by Google Cloud
    message_id = future.result()
    print(f"Published message ID: {message_id}")

def callback(message):
    """Processes messages received from the subscription."""
    print(f"Received message: {message.data.decode('utf-8')}")
    # Acknowledge the message so it gets removed from the queue
    message.ack()

def listen_for_messages():
    """Starts listening for streaming messages."""
    print(f"Listening for messages on {subscription_path}...")
    streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
    
    # Keep the main thread alive for a few seconds to catch messages
    import time
    try:
        time.sleep(5)  # Listen for 5 seconds
    except KeyboardInterrupt:
        pass
    
    streaming_pull_future.cancel()  # Stop listening
    streaming_pull_future.result()  # Close connection

if __name__ == "__main__":
    # Create the pipeline infrastructure
    setup_pubsub()
    
    # Publish a sample message
    publish_message("Hello from VS Code and Python1")
    publish_message("Hello from VS Code and Python2")
    publish_message("Hello from VS Code and Python3")
    publish_message("Hello from VS Code and Python4")
    
    # Read the message back
    #listen_for_messages()