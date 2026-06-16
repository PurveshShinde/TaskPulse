import os
import uuid
import psycopg2
import redis
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="TaskPulse API")

# Setup connections
def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "postgres-db"),
            database=os.getenv("DB_NAME", "taskpulse"),
            user=os.getenv("DB_USER", "taskpulse_user"),
            password=os.getenv("DB_PASSWORD", "taskpulse_secure_pass_123")
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis-cache"),
    port=6379,
    decode_responses=True
)

class TaskRequest(BaseModel):
    action: str
    payload: dict = {}

@app.on_event("startup")
def startup_event():
    # Initialize the tasks table if it doesn't exist
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id VARCHAR(255) PRIMARY KEY,
                action VARCHAR(255) NOT NULL,
                payload JSONB,
                status VARCHAR(50) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        cursor.close()
        conn.close()

@app.post("/api/tasks", status_code=status.HTTP_202_ACCEPTED)
def create_task(request: TaskRequest):
    task_id = str(uuid.uuid4())
    
    # 1. Insert into PostgreSQL with status 'pending'
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
        
    try:
        cursor = conn.cursor()
        import json
        cursor.execute(
            "INSERT INTO tasks (id, action, payload, status) VALUES (%s, %s, %s, %s)",
            (task_id, request.action, json.dumps(request.payload), "pending")
        )
        conn.commit()
        cursor.close()
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

    # 2. Push task ID to Redis
    try:
        redis_client.lpush("taskpulse_queue", task_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Redis connection failed: {e}")

    return {"task_id": task_id, "status": "pending"}

@app.get("/api/tasks/{task_id}")
def get_task(task_id: str):
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
        
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, action, status FROM tasks WHERE id = %s", (task_id,))
        row = cursor.fetchone()
        cursor.close()
        
        if not row:
            raise HTTPException(status_code=404, detail="Task not found")
            
        return {
            "task_id": row[0],
            "action": row[1],
            "status": row[2]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()
