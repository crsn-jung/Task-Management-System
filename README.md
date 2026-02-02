# AI Task Management System

## Role Track
Option D: AI/LLM Developer Track

## Tech Stack
- **Language**: Python 3.11
- **Framework**: FastAPI, Uvicorn
- **Database**: JSON File
- **Other Tools**: Scikit-learn, NumPy
- **Testing**: Pytest, Httpx

## Features Implemented
- [x] **RESTful API CRUD**: Complete Create, Read, Update, and Delete operations for tasks.
- [x] **Smart Semantic Search**: Search tasks using natural language queries using TF-IDF and Cosine Similarity.
- [x] **Similar Task Detection**: AI-powered endpoint to find tasks semantically related to a specific task ID to prevent duplication.
- [x] **Robust Error Handling**: Proper HTTP status codes (404, 422, 500) and input validation using Pydantic.
- [x] **Data Persistence**: Lightweight JSON storage implementation that persists data across restarts.

## Setup Instructions

### 1. Prerequisites
- Python 3.11
- Git installed.

### 2. Installation steps
Open terminal and run:

```bash
# Navigate to project folder
cd Task_system

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
The system uses default settings optimized for local testing. No complex setup is needed.
Optionally, you can create a `.env` file in the root directory to customize settings:
```bash
DB_FILE_PATH=tasks_data.json
PROJECT_NAME="AI Task Manager"
```

### 4. Running the application
Run as a module:`python -m src.main`
You should see: `INFO: Uvicorn running on http://0.0.0.0:8000`

## API Documentation
Access the interactive Swagger UI at: `http://127.0.0.1:8000/docs`

### Key Endpoints
### 1. Create Task
- **POST** `/tasks/`, click `Try it out`

- **Body**:
```bash
{
  "title": "Fix critical bug in auth",
  "description": "Users cannot login",
  "priority": "high",
  "tags": ["bug", "backend"]
}
```
Click Execute and confirm response status `201 Created`

Create another task :
```bash
{
  "title": "Buy milk and eggs",
  "description": "Go to the supermarket",
  "priority": "low",
  "tags": ["personal"]
}
```

### 2. AI Smart Search
- **GET** `/tasks/search/smart`, click `Try it out`, enter the query`login issue
`then click `Execute`

- **Response**: Returns tasks sorted by semantic relevance score.
```bash
JSON
[
  {
    "task": { "title": "Fix critical bug in auth", ... },
    "similarity_score": 0.20851
  }
```

### 3. Similar Task Detection
- **GET** `/tasks/{task_id}/similar`

- **Description**: Finds other tasks in the database that are contextually similar to the specified task.

### 4. Update Task
- **PUT** `/tasks/{task_id}`, Copy the `task_id` of an existing task

- **Body**: (Partial updates)
```bash
JSON
{ "status": "completed" }
```

## Design Decisions
### 1. Choice of AI Implementation (Scikit-learn vs OpenAI)
I chose Scikit-learn with TF-IDF instead of an external LLM API (like OpenAI) for this submission because:

- Verifiability: It runs locally without requiring the reviewer to have an API Key.

- Performance: Instant response times suitable for typical task management list sizes.

- Determinism: The results are mathematically consistent, making testing and debugging reliable.

### 2. Architecture: Layered Design
I implemented a strict separation of concerns:

- `routes/`: Handles HTTP requests and responses.

- `services/`: Contains business logic (CRUD) and AI algorithms.

- `models/`: Defines Pydantic schemas for validation.

- `utils/`: Handles low-level data storage. This ensures the code is modular. 

### 3. JSON File Storage
I opted for a custom JSON persistence layer instead of SQLite/Dockerized DB to ensure the project is "Zero Setup". The reviewer can simply clone and run without configuring database drivers or containers.
## Challenges & Solutions
### Challenge 1: Handling Cold Start for AI
**Problem**: The TF-IDF vectorizer requires a vocabulary to function. When the application starts with an empty database, the AI service would crash. 
<br>**Solution**: Implemented boundary checks in `ai_service.py`. If the task list is empty or the corpus contains no valid words, the service gracefully returns an empty list instead of throwing an Internal Server Error.

### Challenge 2: Module Resolution in Python
**Problem**: Running `python src/main.py` caused `ModuleNotFoundError`. 
<br>**Solution**: Adjusted the running method to use `python -m src.main` or `uvicorn`, treating `src` as a proper package, and ensuring `__init__.py` files exist in all subdirectories.

## Future Improvements
- **Vector Database**: Replace the in-memory TF-IDF calculation with a proper Vector DB to scale to 100k+ tasks.

- **Advanced LLM Integration**: Integrate LLM to generate task summaries or break down complex tasks into subtasks (Agentic workflow).

- **User Authentication**: Add JWT authentication to support multiple users.

- **Frontend**: Build a React/Vue dashboard to visualize the task dependencies and AI suggestions.

## Time Spent
Approximately 4 hours