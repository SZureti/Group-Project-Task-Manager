# Group-Project: Task-Manager

## Task Manager

| Section | Branch                                           | Description                                                                                                                                          | Developer        |
| ------- | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| 1       | Team Lead (`main` branch)                        | Builds and pushes the Docker Compose skeleton (PostgreSQL + Django + React/Vite), shared database models, initial migrations, and placeholder stubs. | Saipher          |
| 2       | Branch 1 (Backend 1 — `feature-auth-backend`)    | User Registration, Login, Logout, and User Info API + tests.                                                                                         | Donald           |
| 3       | Branch 2 (Backend 2 — `feature-tasks-backend`)   | Task & Sub-Task CRUD, owner authorization, and Completion Constraint + tests.                                                                        | Matthew          |
| 4       | Branch 3 (Frontend 1 — `feature-auth-frontend`)  | React Register, Login, Logout, and Navbar UI.                                                                                                        | Akanni           |
| 5       | Branch 4 (Frontend 2 — `feature-tasks-frontend`) | React Task & Sub-Task CRUD and Completion Constraint UI.                                                                                             | Saipher & LaToya |

## Assignment Overview

Build a todo list application where users register, log in, and manage their own tasks. Each task can be broken down into sub-tasks, and a task can't be completed until all of its sub-tasks are.

## Tech Stack

There is no required tech stack. Use any languages, frameworks, and database you like, as long as every requirement below is met.

## Data Model

```mermaid
erDiagram
    USER ||--o{ TASK : owns
    TASK ||--o{ SUB_TASK : contains
```

### User

The fields are up to you, but they must support registration, login, and returning the user's info.

### Task

| Field        | Description                  |
| ------------ | ---------------------------- |
| Title        | Short name of the task       |
| Description  | Details about the task       |
| Status       | Completed or not completed   |
| Date started | Date the task was started    |
| Due date     | Date the task is due         |
| User         | The user the task belongs to |

### Sub-Task

| Field        | Description                      |
| ------------ | -------------------------------- |
| Title        | Short name of the sub-task       |
| Description  | Details about the sub-task       |
| Status       | Completed or not completed       |
| Date started | Date the sub-task was started    |
| Due date     | Date the sub-task is due         |
| Task         | The task the sub-task belongs to |

## Requirements

### 1. User Authentication

- [ ] A user can register
- [ ] A user can log in
- [ ] A user can log out
- [ ] A logged-in user can view their own info

### 2. User Authorization

- [ ] Tasks and sub-tasks are only accessible to logged-in users
- [ ] A user can only view, update, and delete their own tasks and sub-tasks
- [ ] A user can't add sub-tasks to another user's task

### 3. Tasks

- [ ] A user can create, view, update, and delete tasks
- [ ] Every task belongs to a user
- [ ] Deleting a user deletes all of their tasks

### 4. Sub-Tasks

- [ ] A user can create, view, update, and delete sub-tasks
- [ ] Every sub-task belongs to a task
- [ ] Deleting a task deletes all of its sub-tasks

### 5. Completion Constraint

A task can't be marked completed unless all of its sub-tasks are completed.

- [ ] Completing a task with one or more incomplete sub-tasks is rejected with a clear error, and the task's status doesn't change
- [ ] A task with no sub-tasks can be completed at any time
- [ ] A completed task can't end up with an incomplete sub-task. Adding an incomplete sub-task to a completed task, or reopening one of its sub-tasks, sets the task back to not completed

| Sub-tasks                 | Can the task be completed? |
| ------------------------- | -------------------------- |
| None                      | Yes                        |
| All completed             | Yes                        |
| One or more not completed | No                         |
