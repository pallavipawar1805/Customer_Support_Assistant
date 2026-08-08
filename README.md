# Customer Support AI Assistant

A customer support AI assistant built with **FastAPI, React, and Google Gemini**.

## Features

* Customer support ticket management
* Ticket search and filtering
* AI-powered customer support chat
* Google Gemini API integration
* Customer support ticket dataset
* Data exploration and cleaning scripts
* React frontend
* FastAPI backend

## Technologies Used

* **Python**
* **FastAPI**
* **Google Gemini**
* **Pandas**
* **React**
* **Vite**
* **Git & GitHub**
* **Docker**

## Project Structure

```text
customer_support_ai/
│
├── app/
│   ├── ai/
│   │   ├── agent.py
│   │   ├── chat.py
│   │   ├── memory.py
│   │   ├── prompts.py
│   │   └── tools.py
│   │
│   ├── api/
│   │   └── routes/
│   │       ├── chat.py
│   │       ├── orders.py
│   │       └── tickets.py
│   │
│   ├── services/
│   │   └── ticket_service.py
│   │
│   ├── config.py
│   └── main.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── frontend/
│
├── scripts/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── .gitignore
```

## Backend Setup

Create and activate the Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit the `.env` file to GitHub.

The `.env.example` file can be shared because it does not contain the actual API key.

## Running the Backend

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

FastAPI's interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Running the Frontend

Open another terminal and go to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

## Data

Customer support ticket data is stored in:

```text
data/raw/
data/processed/
```

The `scripts/` directory contains scripts for:

* Exploring the dataset
* Validating the dataset
* Cleaning the dataset
* Testing the AI
* Testing the chat functionality
* Testing the ticket service

## Testing

Run the AI test:

```bash
python -m scripts.test_ai
```

Run the chat test:

```bash
python -m scripts.test_chat
```

Run the ticket service test:

```bash
python -m scripts.test_service
```

## Docker

The project also includes Docker configuration for running the backend in a container.

Build and start the application using:

```bash
docker compose up --build
```

Stop the containers using:

```bash
docker compose down
```

## Git Workflow

After making changes to the project:

```bash
git status
git add .
git commit -m "Describe your changes"
git push
```

## Project Status

**Version 1.0**

The Customer Support AI Assistant has been implemented, tested locally, and pushed to GitHub.
