# Task & Habit Tracker

A full-stack productivity application for managing daily tasks and tracking habits over time, built from scratch with Django and Vue.js. This project was developed as a comprehensive portfolio piece to demonstrate a scalable backend architecture, a reactive and type-safe frontend, and a secure, feature-rich, and dynamic user experience.

![Dashboard](image.png)

## Key Features

The application is feature-complete based on the initial project plan, with all core systems fully functional.

### Core Architecture & Authentication

- **Backend**: A scalable, modular Django project connected to a PostgreSQL database. The backend is structured into self-contained apps for users, tasks, habits, and notifications for clean code organization.

- **Frontend**: A modern Vue 3 + TypeScript project built with Vite for a fast development experience and Pinia for centralized state management.

- **User Authentication**: A complete token-based authentication system using dj-rest-auth is fully functional. All API endpoints are secured, and the frontend features protected routes, session persistence, and a full login/registration flow.

### Task Management

- **Full CRUD Functionality**: Users can create, read, update, and delete tasks through an intuitive UI.

- **Interactive Modals**: A single, reusable modal handles both creating new tasks and editing existing ones, pre-filling data for a smooth editing experience.

- **Dynamic Filtering**: The "My Tasks" page allows users to dynamically filter tasks by their status (All, Active, Completed) and by category.

### Habit Management

- **Full CRUD Functionality**: Users can create, read, update, and delete habits.

- **Interactive Cards**: Each habit card displays weekly progress and allows users to mark a habit as complete for the day with an optimistic UI update for instant feedback.

- **Dynamic UI**: The habit creation modal fetches all choice data (icons, categories, etc.) directly from a dedicated Django API endpoint, ensuring consistency between the frontend and backend.

### Dynamic Pages & Data Visualization

- **Dashboard**: A fully dynamic dashboard provides real-time user statistics (Tasks Today, Completion Rate, Day Streak, Habits Done) calculated on the backend.

- **Calendar View**: A comprehensive calendar page provides a visual overview of user activity by fetching and displaying tasks and habit logs for any given month.

- **Analytics Page**: A detailed analytics page features dynamic stat cards for key metrics, interactive charts (powered by Chart.js) for task trends and category distribution, and a custom-built heat map to visualize habit consistency.

### Notifications & Settings

- **Notifications System**: A dedicated page serves as a central hub for all user notifications. The backend automatically generates alerts for upcoming task due dates and habit streak milestones.

- **Functional Settings Page**: Users can securely change their account password, set notification preferences, export all their data as a JSON file, and permanently delete their account with password confirmation.

## Technology Stack

### Backend

- **Framework**: Django, Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: dj-rest-auth for token-based authentication

### Frontend

- **Framework/Library**: Vue.js 3 (Composition API)
- **Language**: TypeScript
- **Build Tool**: Vite
- **State Management**: Pinia
- **Routing**: Vue Router
- **Data Visualization**: Chart.js

## Getting Started

To get a local copy up and running, follow these simple steps.

### Prerequisites

- Python 3.10+
- Node.js and npm
- PostgreSQL

### Backend Setup

1. **Clone the repo**

   ```bash
   git clone https://github.com/your_username/your_repository.git
   ```

2. **Navigate to the backend directory**

   ```bash
   cd server
   ```

3. **Create and activate a virtual environment**

   ```bash
   # For Windows
   python -m venv venv
   .\venv\Scripts\activate

   # For macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install Python dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up your PostgreSQL database and update the DATABASES configuration in `server/backend/settings.py`.**

6. **Run database migrations**

   ```bash
   python manage.py migrate
   ```

7. **Start the Django server**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Navigate to the frontend directory in a new terminal**

   ```bash
   cd ui
   ```

2. **Install NPM packages**

   ```bash
   npm install
   ```

3. **Start the Vite development server**
   ```bash
   npm run dev
   ```

The application will be available at `http://localhost:5173`.
