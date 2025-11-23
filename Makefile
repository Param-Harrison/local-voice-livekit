.PHONY: dev build down logs clean agent frontend

# Start all services in development mode
dev:
	docker compose up --build

# Rebuild and start all services
build:
	docker compose up --build

# Stop all services
down:
	docker compose down

# View logs for all services
logs:
	docker compose logs -f

# Stop services and remove volumes (clean slate)
clean:
	docker compose down -v

# Rebuild and start only the agent service
agent:
	docker compose up --build -d agent
	docker compose logs -f agent

# Rebuild and start only the frontend service
frontend:
	docker compose up --build -d frontend
	docker compose logs -f frontend
