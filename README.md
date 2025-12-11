# spy-cat-agency
Tech Stack
- **Python 3.11+**
- **FastAPI**
- **SQLAlchemy** 
- **PostgreSQL + asyncpg** 
- **Pytest + AnyIO** 
- **Docker**

---

##  Getting Started

### 1. Installation

**Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/SpyCatAgency.git](https://github.com/your-username/SpyCatAgency.git)
   cd SpyCatAgency
   ```
### 2. Create and activate a virtual environment:


Windows
```bash
python -m venv venv
.\venv\Scripts\activate
```

Mac/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

# Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Create a .env file in the root directory.
```bash
POSTGRES_DB=db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=foo
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

# Running the Application

```bash
uvicorn app.main:app --reload
```

# Running using Docker

```bash
docker-compose up --build
```

## The API will be available at:

- API Root: http://127.0.0.1:8000

- Interactive Documentation (Swagger UI): http://127.0.0.1:8000/docs

# Running Tests
```bash
python -m pytest
```

# Endpoints

## Spy Cats
- GET	/cats/	List all spy cats
- POST	/cats/create/	Recruit a new spy cat
- GET	/cats/{cat_id}/	Get details of a specific cat
- PATCH	/cats/update/{cat_id}/	Update salary or details
- DELETE	/cats/delete/{cat_id}/	Remove a spy cat

## Missions
- GET	/missions/	List all missions
- POST	/missions/create/	Create a new mission
- GET	/missions/{mission_id}/	Get mission details
- DELETE	/missions/delete/{mission_id}/	Delete a mission
- POST	/missions/{mission_id}/assign_cat/	Assign a cat to a mission

## Targets
- PATCH	/targets/{target_id}/notes	Update notes for a target
- PATCH	/targets/{target_id}/complete	Mark a target as complete