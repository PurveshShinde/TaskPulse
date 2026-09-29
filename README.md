<div align="center">

# 🚀 TaskPulse

**A Distributed Microservices Task Orchestrator**

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/react-%2320232a.svg?style=for-the-badge&logo=react&logoColor=%2361DAFB)](https://reactjs.org/)
[![PostgreSQL](https://img.shields.io/badge/postgresql-4169e1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

*TaskPulse is a polyglot asynchronous work queue system created as a hands-on project to learn and explore **backend microservices** and **Docker containerization**. Instead of building a monolith, this project separates concerns across multiple specialized services, communicating asynchronously via a message broker to demonstrate advanced distributed systems concepts and DevOps best practices.*

</div>

---

## 🏗️ Architecture Overview

The system is composed of **5 distinct containerized services**, each with a dedicated responsibility:

| Service | Technology | Description |
| :--- | :--- | :--- |
| 🌐 **Frontend** | React / Vite / Nginx | A fast, static SPA served natively through a lightweight Nginx Alpine container. |
| ⚡ **Backend API** | Python / FastAPI | Decoupled REST API that instantly accepts requests, drops payloads into Redis, and returns `202 Accepted` to optimize user-perceived latency. |
| ⚙️ **Worker** | Python | Isolated background process using `blpop` to constantly listen to the Redis queue, process heavy tasks asynchronously, and write results to the DB. |
| 📬 **Message Broker** | Redis | Acts as the glue between the fast-responding Backend API and the heavy-lifting Background Worker. |
| 🗄️ **Database** | PostgreSQL | The persistent source of truth for all task statuses. |

---

## ✨ Key Features & DevOps Best Practices

- 🚀 **Asynchronous Event-Driven Processing:** Decouples heavy backend jobs from the main API thread. The user never has to wait for a long-running process to finish before getting a response.
- 🔐 **Zero-Trust Network Isolation:** Utilizes two custom Docker bridge networks (`frontend-tier` and `backend-tier`). The PostgreSQL database and Redis cache are placed exclusively on the `backend-tier`, rendering them completely invisible and inaccessible to the frontend or public internet.
- 📦 **Multi-Stage & Non-Root Containers:** All custom services (Frontend, API, Worker) use highly optimized multi-stage Alpine Dockerfile builds to minimize image sizes and attack surfaces. The Python containers are explicitly configured to run as non-root users.
- ⚖️ **Resource Constraints:** Enforces strict CPU and Memory limits (e.g., `cpus: '0.5'`, `memory: 512M`) on background jobs directly within the Compose configuration to ensure predictable performance in production.
- 🔄 **Continuous Integration (CI/CD):** A GitHub Actions pipeline automatically verifies the build states of all multi-stage Docker configurations on every push to the `main` branch.

---

## 🚦 Getting Started

To spin up the entire Orchestrator locally on your machine, you only need **Docker** installed.

### 1️⃣ Clone the repository
```bash
git clone <your-repo-url>
cd taskpulse
```

### 2️⃣ Start the cluster
```bash
docker compose up -d --build
```

### 3️⃣ Access the Application
Once the containers are up and running, you can access the various services:
- 🖥️ **Frontend Dashboard:** [http://localhost:80](http://localhost:80)
- 📖 **Backend API Docs (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)
- 🗃️ **pgAdmin (Database Manager):** [http://localhost:5050](http://localhost:5050)

### 4️⃣ Test the Flow
Submit a task through the frontend dashboard and watch as the status updates from `Pending` to `Completed` as the background worker processes it!

### 🖼️ Screenshots

*Architecture:*
![TaskPulse Architecture](./images/TaskPulse.png)

*Pending State:*
![Pending Task](./images/pending.png)

*Completed State:*
![Completed Task](./images/completed.png)

---

## 🛑 Stopping the Services

To completely stop and remove all containers, networks, and volumes associated with TaskPulse:

```bash
docker compose down
```

---
<div align="center">
  <i>Built with ❤️ to demonstrate modern microservice architecture</i>
</div>
