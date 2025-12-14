# Hackathon II: Todo Web Application

This is a full-stack todo application built as part of the Hackathon II challenge, implementing spec-driven development with Claude Code and Spec-Kit Plus.

## Project Structure

```
hackathon-todo/
├── .spec-kit/                    # Spec-Kit configuration
│   └── config.yaml
├── specs/                        # Spec-Kit managed specifications
│   ├── overview.md               # Project overview
│   ├── architecture.md           # System architecture
│   ├── features/                 # Feature specifications
│   │   ├── task-crud.md
│   │   └── authentication.md
│   ├── api/                      # API specifications
│   │   └── rest-endpoints.md
│   ├── database/                 # Database specifications
│   │   └── schema.md
│   └── ui/                       # UI specifications
│       ├── components.md
│       └── pages.md
├── frontend/                     # Next.js application
│   └── CLAUDE.md
├── backend/                      # FastAPI application
│   └── CLAUDE.md
├── CLAUDE.md                     # Root Claude Code instructions
├── docker-compose.yml
└── README.md
```

## Tech Stack

- **Frontend**: Next.js 14 (App Router), TypeScript, Tailwind CSS
- **Backend**: Python FastAPI
- **Database**: SQLModel with Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Spec-Driven**: GitHub Spec-Kit for specification management

## Features

- [ ] Task CRUD operations (Create, Read, Update, Delete)
- [ ] User authentication and authorization
- [ ] Task filtering and sorting
- [ ] Responsive UI design

## Getting Started

### Prerequisites

- Node.js (v18 or higher)
- Python (v3.9 or higher)
- uv

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Using Claude Code with Specifications

This project uses spec-driven development. To implement features:

1. Review the relevant specification: `@specs/features/task-crud.md`
2. Ask Claude Code to implement: "Implement @specs/features/task-crud.md"
3. Claude Code will read the spec and implement according to specifications

## API Endpoints

All API endpoints require JWT authentication:

- `GET /api/{user_id}/tasks` - Get all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion

## Authentication Flow

1. User signs up/signs in via Better Auth on the frontend
2. Better Auth issues JWT tokens
3. Frontend includes JWT in API request headers
4. Backend verifies JWT and extracts user ID
5. Backend filters data based on authenticated user ID

## Development Workflow

1. **Specification First**: Always read relevant specs before implementing
2. **Reference Specs**: Use `@specs/features/[feature].md` format
3. **Implement Backend**: Follow `@backend/CLAUDE.md` guidelines
4. **Implement Frontend**: Follow `@frontend/CLAUDE.md` guidelines
5. **Test and Iterate**: Validate against specifications

## Environment Variables

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:4000
```

### Backend (.env)
```
DATABASE_URL=your_neon_db_connection_string
BETTER_AUTH_SECRET=your_auth_secret
```

## Commands

- Frontend: `cd frontend && npm run dev`
- Backend: `cd backend && uvicorn main:app --reload`
- Both: `docker-compose up`

## Contributing

This project uses Claude Code and Spec-Kit Plus for spec-driven development. All features should be implemented according to the specifications in the `/specs` directory.