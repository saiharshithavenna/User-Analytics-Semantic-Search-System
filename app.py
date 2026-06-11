from fastapi import FastAPI, Query
from datetime import datetime
from bson import ObjectId

from models import EventRequest
from database import events_collection
from embedding import generate_embedding
from chroma_client import collection

app = FastAPI(
    title="User Analytics + Semantic Search System"
)

# Track Event API

@app.post("/track")
def track_event(event: EventRequest):

    print("\n===== TRACK EVENT API CALLED =====")
    print("Request Data:", event)

    # Use current timestamp if not provided
    timestamp = (
        event.timestamp
        if event.timestamp
        else datetime.utcnow().isoformat()
    )

    # MongoDB document
    document = {
        "userId": event.userId,
        "event": event.event,
        "metadata": event.metadata,
        "timestamp": timestamp
    }

    # Save the event in MongoDB
    result = events_collection.insert_one(document)

    print("MongoDB Inserted ID:", result.inserted_id)

    # Generate embedding
    embedding = generate_embedding(event.event)

    print("Embedding Generated")
    print("Embedding Length:", len(embedding))

    # Store embedding in ChromaDB
    collection.add(
        ids=[str(result.inserted_id)],
        embeddings=[embedding],
        documents=[event.event],
        metadatas=[
            {
                "userId": event.userId
            }
        ]
    )

    print("Stored in ChromaDB Successfully")

    return {
        "message": "Event tracked successfully",
        "id": str(result.inserted_id)
    }


# Analytics API

@app.get("/analytics")
def analytics(
    event: str = None,
    from_date: str = Query(None, alias="from"),
    to_date: str = Query(None, alias="to")
):

    print("\n===== ANALYTICS API CALLED =====")

    query = {}

    # Filter by event type
    if event:
        query["event"] = event

    events = list(
        events_collection.find(query)
    )

    total_events = len(events)

    events_per_user = {}

    for event_record in events:

        user_id = event_record["userId"]

        if user_id not in events_per_user:
            events_per_user[user_id] = 0

        events_per_user[user_id] += 1

    most_active_users = sorted(
        events_per_user.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print("Total Events:", total_events)

    return {
        "totalEvents": total_events,
        "eventsPerUser": events_per_user,
        "mostActiveUsers": most_active_users[:5]
    }

# Semantic Search API

@app.get("/search")
def semantic_search(query: str):

    print("\n===== SEARCH API CALLED =====")
    print("Search Query:", query)

    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    ids = results["ids"][0]

    response = []

    for event_id in ids:

        record = events_collection.find_one(
            {
                "_id": ObjectId(event_id)
            }
        )

        if record:

            response.append(
                {
                    "userId": record["userId"],
                    "event": record["event"],
                    "timestamp": record["timestamp"]
                }
            )

    print("Search Results Found:", len(response))

    return response