import os
import time
import redis
import psycopg2

# Connect to Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis-cache"),
    port=6379,
    decode_responses=True
)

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
        print(f"Database connection error: {e}")
        return None

def process_task(task_id):
    print(f"Worker received task: {task_id}")
    
    # Simulate heavy processing work
    print(f"Task {task_id}: Processing started...")
    time.sleep(5)
    print(f"Task {task_id}: Processing finished. Updating database...")

    # Update database
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE tasks SET status = %s WHERE id = %s",
                ("completed", task_id)
            )
            conn.commit()
            cursor.close()
            print(f"Task {task_id}: Successfully marked as completed.")
        except Exception as e:
            print(f"Task {task_id}: Error updating database: {e}")
            conn.rollback()
        finally:
            conn.close()
    else:
        print(f"Task {task_id}: Failed to connect to database. Status update failed.")

def main():
    print("Worker started. Listening for tasks on 'taskpulse_queue'...")
    while True:
        try:
            # blpop blocks until a task is available
            # It returns a tuple: (queue_name, task_id)
            result = redis_client.blpop("taskpulse_queue", timeout=0)
            if result:
                _, task_id = result
                process_task(task_id)
        except Exception as e:
            print(f"Worker error: {e}")
            time.sleep(2)  # Avoid tight loop in case of connection issues

if __name__ == "__main__":
    main()
