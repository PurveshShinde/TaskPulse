# TaskPulse

**A Distributed Microservices Task Orchestrator**

![TaskPulse Architecture](./images/TaskPulse.png)

TaskPulse is a polyglot asynchronous work queue system built to demonstrate advanced distributed systems concepts and DevOps best practices. Instead of building a monolith, this project separates concerns across multiple specialized services, communicating asynchronously via a message broker.

## Architecture Overview

The system is composed of 5 distinct containerized services:

1. **Frontend (React / Vite / Nginx):** A fast, static single-page application served natively through a lightweight Nginx Alpine container. 
2. **Backend API (Python / FastAPI):** A decoupled REST API that instantly accepts incoming requests, drops the payload into a Redis queue, and returns an immediate `202 Accepted` status to optimize user-perceived latency.
3. **Background Worker (Python):** A completely isolated background process that uses `blpop` to constantly listen to the Redis queue, process heavy tasks asynchronously, and write the final results to the database.
4. **Message Broker (Redis):** Acts as the glue between the fast-responding Backend API and the heavy-lifting Background Worker.
5. **Database (PostgreSQL):** The persistent source of truth for all task statuses.

## Key Features & DevOps Best Practices

* **Asynchronous Event-Driven Processing:** Decouples heavy backend jobs from the main API thread. The user never has to wait for a long-running process to finish before getting a response.
* **Zero-Trust Network Isolation:** Utilizes two custom Docker bridge networks (`frontend-tier` and `backend-tier`). The PostgreSQL database and Redis cache are placed exclusively on the `backend-tier`, rendering them completely invisible and inaccessible to the frontend or public internet.
* **Multi-Stage & Non-Root Containers:** All custom services (Frontend, API, Worker) use highly optimized multi-stage Alpine Dockerfile builds to minimize image sizes and attack surfaces. The Python containers are explicitly configured to run as non-root users.
* **Resource Constraints:** Enforces strict CPU and Memory limits (e.g., `cpus: '0.5'`, `memory: 512M`) on background jobs directly within the Compose configuration to ensure predictable performance in production.
* **Continuous Integration (CI/CD):** A GitHub Actions pipeline automatically verifies the build states of all multi-stage Docker configurations on every push to the `main` branch.

## Getting Started

To spin up the entire Orchestrator locally on your machine, you only need Docker installed.

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd taskpulse
   ```

2. **Start the cluster:**
   ```bash
   docker compose up -d --build
   ```

3. **Access the Application:**
   - **Frontend Dashboard:** [http://localhost:80](http://localhost:80)
   - **Backend API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
   - **pgAdmin (Database Manager):** [http://localhost:5050](http://localhost:5050)

4. **Test the flow:**
   Submit a task through the frontend dashboard and watch as the status updates from `Pending` to `Completed` as the background worker processes it!

   *Pending State:*
   ![Pending Task](./images/pending.png)

   *Completed State:*
   ![Completed Task](./images/completed.png)

## Stopping the Services

To stop and remove all containers, networks, and volumes associated with TaskPulse:

```bash
docker compose down
```
