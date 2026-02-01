# Quickstart Guide: Hackathon II: The Evolution of Todo

## Prerequisites

### System Requirements
- Python 3.11
- Node.js 18+ / npm 8+
- Docker Desktop (for containerization)
- Git
- UV package manager (for Python dependency management)

### Environment Setup
```bash
# Install UV for Python package management
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc

# Clone the repository
git clone <repository-url>
cd hackathon-todo

# Install Python dependencies
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip sync requirements.txt
```

## Phase I: Console Application Setup

### Running the Console App
```bash
# Activate virtual environment
source .venv/bin/activate

# Navigate to console app directory
cd src/

# Run the console application
python main.py
```

### Console Commands
- `add <title> [description]` - Add a new task
- `list [status]` - List tasks (all, pending, completed)
- `complete <id>` - Mark task as complete
- `update <id> <new_title> [new_description]` - Update task
- `delete <id>` - Delete a task
- `quit` - Exit application

## Phase II: Full-Stack Web Application

### Backend Setup
```bash
# Navigate to backend directory
cd backend/

# Install Python dependencies
uv pip sync requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://username:password@localhost/todo_db"
export BETTER_AUTH_SECRET="your-secret-key"

# Run the backend server
uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend/

# Install dependencies
npm install

# Set environment variables
export NEXT_PUBLIC_API_BASE_URL="http://localhost:8000"

# Run the development server
npm run dev
```

### API Endpoints
- `GET /api/{user_id}/tasks` - List all tasks
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get task details
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

## Phase III: AI Chatbot Integration

### MCP Server Setup
```bash
# Navigate to MCP server directory
cd mcp-server/

# Install dependencies
pip install -r requirements.txt

# Run the MCP server
python main.py
```

### Running the Complete System
```bash
# Terminal 1: Backend
cd backend/
uvicorn main:app --reload --port 8000

# Terminal 2: MCP Server
cd mcp-server/
python main.py

# Terminal 3: Frontend
cd frontend/
npm run dev
```

## Phase IV: Containerized Deployment

### Building Docker Images
```bash
# Build backend image
cd backend/
docker build -t todo-backend .

# Build frontend image
cd frontend/
docker build -t todo-frontend .

# Build MCP server image
cd mcp-server/
docker build -t todo-mcp-server .
```

### Running with Docker Compose
```bash
# From root directory
docker-compose up -d
```

### Deploying to Minikube
```bash
# Start Minikube
minikube start

# Install Helm
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash

# Deploy using Helm
helm install todo-app helm/todo-app/
```

## Phase V: Advanced Cloud Deployment

### Kafka Integration
```bash
# Run Kafka locally with Docker
docker-compose -f docker-compose.kafka.yml up -d

# Or connect to cloud Kafka (Redpanda/Confluent)
# Update environment variables with broker addresses
```

### Dapr Integration
```bash
# Install Dapr CLI
wget -q https://raw.githubusercontent.com/dapr/cli/master/install/install.sh -O - | /bin/bash

# Initialize Dapr
dapr init

# Run application with Dapr sidecar
dapr run --app-id todo-backend --app-port 8000 -- python main.py
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://username:password@localhost/todo_db
BETTER_AUTH_SECRET=your-secret-key
BETTER_AUTH_JWT_SECRET=your-jwt-secret
OPENAI_API_KEY=your-openai-api-key
MCP_SERVER_URL=http://localhost:8001
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your-domain-key
```

## Database Setup

### Local Development
```bash
# Install PostgreSQL locally or use Docker
docker run --name todo-postgres -e POSTGRES_DB=todo_db -e POSTGRES_USER=username -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres:15

# Run migrations
cd backend/
alembic upgrade head
```

### Neon Database Setup
1. Create a Neon project
2. Get the connection string from the Neon dashboard
3. Set DATABASE_URL environment variable

## Authentication Setup

### Better Auth Configuration
```typescript
// frontend/lib/auth.ts
import { betterAuth } from "better-auth";
import { nextCookies } from "better-auth/integrations/next-js";

export const auth = betterAuth({
  database: {
    provider: "postgresql",
    url: process.env.DATABASE_URL!,
  },
  emailAndPassword: {
    enabled: true,
  },
  jwt: {
    secret: process.env.BETTER_AUTH_SECRET!,
  },
  plugins: [
    // Enable JWT plugin for backend verification
    jwt({
      secret: process.env.BETTER_AUTH_JWT_SECRET!,
    })
  ]
});
```

## Troubleshooting

### Common Issues
1. **Database Connection**: Verify DATABASE_URL is set correctly
2. **Port Conflicts**: Ensure ports 8000 (backend), 3000 (frontend), 8001 (MCP) are available
3. **Auth Issues**: Check that BETTER_AUTH_SECRET matches between frontend and backend
4. **Kafka Issues**: Verify broker addresses and network connectivity

### Debug Commands
```bash
# Check backend connectivity
curl http://localhost:8000/health

# Check database connectivity
cd backend && python -c "from db import engine; print(engine.execute('SELECT 1'))"

# Check MCP server
curl http://localhost:8001/health
```