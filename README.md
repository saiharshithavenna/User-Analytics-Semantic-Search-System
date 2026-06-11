# User Analytics System

A simple User Analytics System built using **FastAPI**, **MongoDB Atlas**, **Sentence Transformers**, and **ChromaDB**.

The application allows users to:

* Track user events
* Store events in MongoDB
* Generate vector embeddings for events
* Store embeddings in ChromaDB
* Perform analytics on tracked events
* Perform semantic search using embeddings

# Tech Stack

* Python
* FastAPI
* MongoDB Atlas
* ChromaDB
* Sentence Transformers
* Uvicorn


# Project Structure

```text
project/
│
├── app.py
├── database.py
├── embedding.py
├── chroma_client.py
├── models.py
├── .env
├── requirements.txt
└── chroma_db/
```

# Step 1: Create MongoDB Atlas Account

1. Go to https://www.mongodb.com/cloud/atlas/register
2. Create a free account.
3. Create a new project.
4. Create a free cluster.
5. Create a database user:

   * Username: your_username
   * Password: your_password
6. Add your current IP address under:

   * Network Access → Add IP Address
7. Click **Connect**.
8. Choose **Drivers**.
9. Copy the MongoDB connection string.


# Step 2: Create Database

After connecting:

1. Open Atlas.
2. Click Browse Collections.
3. Create a database:

Collections will be automatically created by the application.


# Step 3: Create Virtual Environment

Create environment:

py -m venv venv
venv\Scripts\activate


# Step 4: Install Dependencies

```bash
pip install fastapi
pip install uvicorn
pip install pymongo
pip install chromadb
pip install sentence-transformers
pip install python-dotenv
```

Or:

```bash
pip install -r requirements.txt
```

# Step 5: Run Application

```bash
py -m uvicorn app:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```


# API Endpoints

## 1. Track Event

### Endpoint

```http
POST /track
```

### Request

```json
{
    "userId": "126",
    "event": "Page_scrolled",
    "metadata": {
        "page": "/page"
    }
}
```

### Response

```json
{
    "message": "Event tracked successfully",
    "id": "6a2a92d47b1c02c624e5e768"
}
```

---

## 2. Analytics

### Endpoint

```http
GET /analytics
```

### Response

```json
{
    "totalEvents": 4,
    "eventsPerUser": {
        "123": 1,
        "124": 1,
        "125": 1,
        "126": 1
    },
    "mostActiveUsers": [
        [
            "123",
            1
        ],
        [
            "124",
            1
        ],
        [
            "125",
            1
        ],
        [
            "126",
            1
        ]
    ]
}
```

---

### Filter By Event

```http
GET /analytics?event=page_view
```

---

## 3. Semantic Search

### Endpoint

```http
GET /search?query=page_view
```

### Response

```json
{
    "totalEvents": 1,
    "eventsPerUser": {
        "123": 1
    },
    "mostActiveUsers": [
        [
            "123",
            1
        ]
    ]
}
```
