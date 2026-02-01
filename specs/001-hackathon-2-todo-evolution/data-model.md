# Data Model: Hackathon II: The Evolution of Todo

## Core Entities

### Task
**Description**: Represents a single todo item with state and metadata
**Fields**:
- id: integer (primary key, auto-generated)
- user_id: string (foreign key to users table, required)
- title: string (required, 1-200 characters)
- description: text (optional, max 1000 characters)
- completed: boolean (default false)
- priority: string (enum: "low", "medium", "high", default "medium")
- due_date: datetime (optional)
- created_at: datetime (auto-generated)
- updated_at: datetime (auto-generated, updates on modification)

**Validation Rules**:
- Title must be 1-200 characters
- Description must be <= 1000 characters if provided
- Priority must be one of "low", "medium", "high"
- Due date must be in the future if provided
- User_id must reference existing user

**State Transitions**:
- pending → completed (via complete_task operation)
- completed → pending (via update_task operation)

### User
**Description**: Represents a registered user (managed by Better Auth)
**Fields**:
- id: string (primary key, provided by auth system)
- email: string (unique, provided by auth system)
- name: string (provided by auth system)
- created_at: timestamp (provided by auth system)

### Tag/Category
**Description**: Optional classification for organizing tasks
**Fields**:
- id: integer (primary key, auto-generated)
- name: string (required, unique per user)
- user_id: string (foreign key to users, required)
- color: string (optional, hex color code)

**Validation Rules**:
- Name must be 1-50 characters
- Name must be unique per user
- Color must be valid hex code if provided

### TaskTag (Many-to-Many Relationship)
**Description**: Links tasks to tags for categorization
**Fields**:
- task_id: integer (foreign key to tasks, part of composite key)
- tag_id: integer (foreign key to tags, part of composite key)

### Conversation
**Description**: Stores chat session context for AI interactions (Phase III)
**Fields**:
- id: integer (primary key, auto-generated)
- user_id: string (foreign key to users, required)
- created_at: datetime (auto-generated)
- updated_at: datetime (auto-generated, updates on modification)

### Message
**Description**: Individual messages in a conversation (Phase III)
**Fields**:
- id: integer (primary key, auto-generated)
- user_id: string (foreign key to users, required)
- conversation_id: integer (foreign key to conversations, required)
- role: string (enum: "user", "assistant", "system")
- content: text (required)
- created_at: datetime (auto-generated)

## Relationships

### Task → User
- Many-to-One relationship (many tasks belong to one user)
- Foreign key: task.user_id → user.id
- Cascade delete: No (tasks preserved if user deleted)

### Task ↔ Tag
- Many-to-Many relationship (many tasks can have many tags)
- Junction table: task_tags
- Foreign keys: task_tags.task_id → task.id, task_tags.tag_id → tag.id

### Conversation → User
- Many-to-One relationship (many conversations belong to one user)
- Foreign key: conversation.user_id → user.id

### Message → Conversation
- Many-to-One relationship (many messages belong to one conversation)
- Foreign key: message.conversation_id → conversation.id

## Database Schema

### Primary Tables
```
users (managed by Better Auth)
├── id (string, PK)
├── email (string, unique)
├── name (string)
└── created_at (timestamp)

tasks
├── id (integer, PK, auto)
├── user_id (string, FK → users.id)
├── title (string, not null)
├── description (text)
├── completed (boolean, default false)
├── priority (string, enum)
├── due_date (datetime)
├── created_at (datetime, auto)
└── updated_at (datetime, auto-update)

tags
├── id (integer, PK, auto)
├── name (string, not null)
├── user_id (string, FK → users.id)
└── color (string)

task_tags (junction)
├── task_id (integer, FK → tasks.id)
└── tag_id (integer, FK → tags.id)

conversations
├── id (integer, PK, auto)
├── user_id (string, FK → users.id)
├── created_at (datetime, auto)
└── updated_at (datetime, auto-update)

messages
├── id (integer, PK, auto)
├── user_id (string, FK → users.id)
├── conversation_id (integer, FK → conversations.id)
├── role (string, enum)
├── content (text, not null)
└── created_at (datetime, auto)
```

## Indexes

### Required Indexes
- tasks.user_id (for filtering by user)
- tasks.completed (for status filtering)
- tasks.priority (for priority-based queries)
- tasks.due_date (for date-based queries)
- tags.user_id (for user-specific tag queries)
- conversations.user_id (for filtering by user)
- messages.conversation_id (for retrieving conversation history)

### Optional Indexes (for performance optimization)
- tasks.created_at (for chronological queries)
- messages.created_at (for chronological message retrieval)