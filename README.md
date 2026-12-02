# Gator Support - Agentic IT Support Assistant

## Overview

This is an AI assistant that helps users search and investigate IT support tickets.

The application uses Gemini to select and execute python functions based on user questions. It retrieves information from a SQLite database and uses the results to provide answers and recommendations.

Notice that all student info and support tickets are simulated.

## Features

- Search support tickets by category.
- Retrieve student tickets using SQL JOIN.
- Find related issues using linear search.
- Count and rank tickets by category.
- Automatically select and execute tools using Gemini.
- Perform multi-step support ticket investigations.
- Interactive command-line interface.
- Automated testing with pytest.

## Tech Stack

- Python 3.12
- SQLite
- Google Gemini API
- python-dotenv
- pytest

## System Architecture

```mermaid
flowchart TD
    U[User] <--> M[main.py - CLI]
    M <--> A[agent.py]
    A <--> G[Gemini API]
    A <--> T[tools.py]
    T <--> DB[(SQLite Database)]
    D[database.py] --> DB

    style A fill:#0021A5,color:#fff
    style DB fill:#FA4616,color:#fff
```


The application is divided into four main parts:

1. User interface
2. AI agent
3. Python tools
4. SQLite database

The agent can call multiple tools depending on the user's request and the results of previous tool calls.

For more details, see the [Technical Design Document](docs/DESIGN.md).

## Project Structure

```text
agentic-support-automation/
├── database.py
├── tools.py
├── agent.py
├── main.py
├── test_tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── docs/
    └── DESIGN.md
```

## Installation/Packages/Dependencies

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the API key

Create a `.env` file in the project directory:

```text
GEMINI_API_KEY=your_api_key_here
```

A free Gemini API key is required to run the agent.

### 5. Run the application

```bash
python main.py
```

The sample database will be created automatically.

## Example Questions

- Show me all Canvas tickets.
- What issues did Johnson report?
- Find tickets related to internet.
- What is the most common IT issue?
- Investigate the most common IT issue and suggest solutions.

## Example Agentic Workflow


```mermaid
flowchart TD
    A[User Question] --> B[Gemini Agent]
    B --> C{Need more data?}
    C -->|Yes| D[Select and Execute Tool]
    D --> E[Retrieve Database Results]
    E --> B
    C -->|No| F[Generate Final Answer]

    style B fill:#0021A5,color:#fff
    style D fill:#FA4616,color:#fff
```


User input:

```text
Investigate the most common IT issue and suggest solutions.
```

Tool execution:

```text
[Tool] Counting tickets by category
[Tool] Searching tickets for WiFi
```

The agent first identifies WiFi as the most common issue. It then retrieves the related tickets and generates an investigation summary.

The category is not hardcoded. The agent selects its next tool based on the results returned from the database.

## Testing

Run the automated tests:

```bash
python -m pytest test_tools.py -v
```

The tests cover SQL queries, keyword searching, ticket counts, and edge cases.

## Potential Improvements

- Add a verified troubleshooting knowledge base.
- Improve search performance for larger datasets.
- Support conversation history.
- Add better API error handling and execution logs.
- Build a web interface using React and FastAPI.
- Add authentication and access control.

More details are available in the technical design document.


## Disclaimer

This is a personal project inspired by UF campus IT
support 

All data is simulated. The application is not affiliated
with UF 

AI-generated recommendations should be reviewed before
being applied to actual systems.