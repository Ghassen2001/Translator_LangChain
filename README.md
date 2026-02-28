# 🌐 Translator App

> AI-powered translation application built with **Groq**, **LangChain LCEL**, **Flask**, and **React**.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
  - [1. Clone the Repository](#1-clone-the-repository)
  - [2. Backend Setup (Flask)](#2-backend-setup-flask)
  - [3. Frontend Setup (React)](#3-frontend-setup-react)
- [Running the App](#running-the-app)
- [API Reference](#api-reference)
  - [POST /api/translate](#post-apitranslate)
  - [GET /api/health](#get-apihealth)
- [Frontend Pages](#frontend-pages)
- [How It Works](#how-it-works)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Overview

This is a full-stack translation web application that leverages **Groq's** ultra-fast LLM inference combined with **LangChain's LCEL** (LangChain Expression Language) for clean prompt composition and runnable chaining. The user types any text, selects source and target languages, and receives an instant AI-powered translation.

The backend is a lightweight **Flask** REST API, and the frontend is a modern **React** single-page application scaffolded with **Vite**.

---

## Features

- **Instant AI translation** between any language pair
- **LangChain LCEL chain** — composable prompt template piped into a Groq runnable
- **Groq API** — blazing-fast inference (sub-second responses)
- **Clean REST API** — simple JSON request/response contract
- **React SPA** with client-side routing (Home page + Translate page)
- **Vite dev proxy** — seamless API calls during development (no CORS hassles)
- **Responsive design** — works on desktop and mobile

---

## Architecture

```
┌─────────────────────┐        HTTP POST /api/translate       ┌──────────────────────────┐
│                     │  ──────────────────────────────────▶   │                          │
│   React Frontend    │                                        │     Flask Backend         │
│   (Vite, port 3000) │  ◀──────────────────────────────────   │     (port 5000)           │
│                     │        { "translation": "..." }        │                          │
└─────────────────────┘                                        │  ┌────────────────────┐  │
                                                               │  │ LangChain LCEL     │  │
                                                               │  │ ChatPromptTemplate  │  │
                                                               │  │       │             │  │
                                                               │  │       ▼             │  │
                                                               │  │ RunnableLambda      │  │
                                                               │  │ (call_groq)         │  │
                                                               │  └────────┬───────────┘  │
                                                               │           │               │
                                                               └───────────┼───────────────┘
                                                                           │
                                                                           ▼
                                                               ┌──────────────────────┐
                                                               │    Groq Cloud API    │
                                                               │  (openai/gpt-oss-20b)│
                                                               └──────────────────────┘
```

---

## Project Structure

```text
Translator_LangChain/
├── README.md                        # This documentation file
│
├── backend/                         # Flask API server
│   ├── app.py                       # Main application — routes, LCEL chain, Groq wrapper
│   └── requirements.txt             # Python dependencies
│
└── frontend/                        # React (Vite) client
    ├── package.json                 # Node dependencies & scripts
    ├── vite.config.js               # Vite config (dev proxy → Flask)
    ├── index.html                   # HTML entry point
    └── src/
        ├── main.jsx                 # React DOM root mount
        ├── App.jsx                  # Router (Home + Translate routes)
        ├── Home.jsx                 # Home / landing page component
        ├── Home.css                 # Home page styles
        ├── Translate.jsx            # Translation form component
        ├── Translate.css            # Translate page styles
        └── index.css                # Global styles
```

---

## Tech Stack

| Layer      | Technology         | Purpose                                         |
| ---------- | ------------------ | ----------------------------------------------- |
| LLM        | **Groq API**       | Ultra-fast cloud inference (openai/gpt-oss-20b) |
| Orchestration | **LangChain LCEL** | Prompt template → Runnable chain composition |
| Backend    | **Flask**          | Lightweight Python REST API                     |
| CORS       | **Flask-CORS**     | Cross-origin requests from the React dev server |
| Frontend   | **React 18**       | Component-based UI                              |
| Routing    | **React Router v7**| Client-side page navigation                     |
| Build Tool | **Vite 6**         | Fast dev server with HMR & proxy support        |

---

## Prerequisites

- **Python 3.9+**
- **Node.js 18+** and **npm**
- A **Groq API key** — get one free at [console.groq.com](https://console.groq.com)

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Translator_LangChain
```

### 2. Backend Setup (Flask)

```bash
cd backend

# (Optional) Create a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup (React)

```bash
cd frontend
npm install
```

---

## Running the App

You need **two terminals** — one for the backend, one for the frontend.

### Terminal 1 — Start Flask

```bash
cd backend

# Set your Groq API key
# Windows (cmd):
set GROQ_API_KEY=your_real_key_here
# Windows (PowerShell):
$env:GROQ_API_KEY="your_real_key_here"
# Linux/macOS:
export GROQ_API_KEY='your_real_key_here'

# Start the server
python app.py
```

Flask will start on **http://localhost:5000**.

### Terminal 2 — Start React

```bash
cd frontend
npm run dev
```

Vite will start on **http://localhost:3000**. All `/api/*` requests are automatically proxied to Flask.

Open **http://localhost:3000** in your browser.

---

## API Reference

### `POST /api/translate`

Translate text from one language to another.

**Request**

```json
{
  "from_language": "English",
  "to_language": "French",
  "statement": "Hello, how are you?"
}
```

| Field           | Type   | Required | Description                  |
| --------------- | ------ | -------- | ---------------------------- |
| `from_language` | string | Yes      | Source language name          |
| `to_language`   | string | Yes      | Target language name          |
| `statement`     | string | Yes      | Text to translate             |

**Response — 200 OK**

```json
{
  "translation": "Bonjour, comment allez-vous ?"
}
```

**Response — 400 Bad Request**

```json
{
  "error": "from_language, to_language, and statement are required."
}
```

**Response — 500 Internal Server Error**

```json
{
  "error": "Error message from Groq..."
}
```

---

### `GET /api/health`

Health check endpoint to verify the server is running.

**Response — 200 OK**

```json
{
  "status": "ok"
}
```

---

## Frontend Pages

| Route        | Component        | Description                                                                 |
| ------------ | ---------------- | --------------------------------------------------------------------------- |
| `/`          | `Home.jsx`       | Landing page — explains the app, tech stack, and links to the translator    |
| `/translate` | `Translate.jsx`  | Translation form — input fields for languages & text, displays the result   |

---

## How It Works

1. **User** opens the React app and navigates to the Translate page.
2. **User** enters text, selects source and target languages, and clicks **Translate**.
3. **React** sends a `POST` request to `/api/translate` with the form data as JSON.
4. **Vite proxy** forwards the request to Flask at `http://localhost:5000`.
5. **Flask** receives the request and invokes the **LangChain LCEL chain**:
   - `ChatPromptTemplate` formats the prompt:
     > *"Translate the following from {from_language} to {to_language}. Provide only the translated text: {statement}"*
   - `RunnableLambda(call_groq)` converts the LangChain prompt into Groq-style messages and calls the **Groq API**.
6. **Groq** returns the translated text via the `openai/gpt-oss-20b` model.
7. **Flask** responds with `{ "translation": "..." }`.
8. **React** displays the translated text in the UI.

---

## Configuration

| Variable       | Where        | Description                              |
| -------------- | ------------ | ---------------------------------------- |
| `GROQ_API_KEY` | Environment  | Your Groq API key (required)             |
| `port` (Flask) | `app.py:121` | Backend port — default `5000`            |
| `port` (Vite)  | `vite.config.js` | Frontend port — default `3000`      |
| `model`        | `app.py:73`  | Groq model ID — default `openai/gpt-oss-20b` |
| `temperature`  | `app.py:75`  | LLM temperature — default `0`           |
| `max_completion_tokens` | `app.py:76` | Max output tokens — default `512` |

---

## Troubleshooting

| Problem                                    | Solution                                                                                  |
| ------------------------------------------ | ----------------------------------------------------------------------------------------- |
| `GROQ_API_KEY environment variable is not set` | Set the env var before running `python app.py` (see [Running the App](#running-the-app)) |
| `Could not reach the server`               | Make sure Flask is running on port 5000 before starting the frontend                      |
| Port 3000 already in use                   | Vite auto-selects the next available port — check the terminal output                     |
| CORS errors in the browser                 | The Vite proxy handles this in dev; in production, `flask-cors` allows all origins        |
| Translation returns an error               | Check that your Groq API key is valid and has quota remaining                             |
| `ModuleNotFoundError`                      | Run `pip install -r requirements.txt` inside the `backend/` directory                     |

---

## License

This project is provided for educational and demonstration purposes.
