from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from openai import OpenAI
import time
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

qdrant_client = QdrantClient("localhost", port=6333)
openai_client = OpenAI(api_key)

COLLECTION_NAME = "robot_memory"
VECTOR_SIZE = 1536  # text-embedding-3-small


def _ensure_collection():
    existing = [c.name for c in qdrant_client.get_collections().collections]
    if COLLECTION_NAME not in existing:
        qdrant_client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=VECTOR_SIZE, distance=Distance.COSINE),
        )


def _text_to_vector(text: str) -> list:
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding


def _unique_id() -> int:
    return int(time.time() * 1000) % (2**31)


def store_memory(text: str):
    _ensure_collection()
    vector = _text_to_vector(text)
    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=_unique_id(),
                vector=vector,
                payload={"text": text, "timestamp": time.time()},
            )
        ],
    )


def get_recent_memories(n: int = 5) -> str:
    _ensure_collection()
    results = qdrant_client.scroll(
        collection_name=COLLECTION_NAME,
        limit=n,
        with_payload=True,
        with_vectors=False,
    )
    points = results[0]
    if not points:
        return ""
    return "\n".join([p.payload.get("text", "") for p in points])


def search_memory(query_text: str, top_k: int = 3) -> list:
    _ensure_collection()
    vector = _text_to_vector(query_text)

    # query_points() is the current API (replaces deprecated .search())
    results = qdrant_client.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=top_k,
        with_payload=True,
    )

    return [r.payload.get("text", "") for r in results.points]


def clear_memory():
    existing = [c.name for c in qdrant_client.get_collections().collections]
    if COLLECTION_NAME in existing:
        qdrant_client.delete_collection(COLLECTION_NAME)
    _ensure_collection()
    print("[Memory] Memory cleared.")