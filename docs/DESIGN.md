
# Technical Design

## 1. Motivation

Baiscally I just want to explore how an AI agent could automate
the process of searching and investigating support
tickets instead of requiring someone to manually
query a database.

## 2. System Architecture

![System Architecture](architecture.png)

The system has four main layers:

- User interface
- AI agent
- Python tools
- Database

I separated these components so that changes to
one part of the application would not require
rewriting the entire system.

## 3. Database Design

The application uses SQLite with two tables.

### Students

| Column | Type | Key |
|---|---|---|
| student_id | INTEGER | Primary Key |
| first_name | TEXT | |
| last_name | TEXT | |

### Tickets

| Column | Type | Key |
|---|---|---|
| ticket_id | INTEGER | Primary Key |
| student_id | INTEGER | Foreign Key |
| category | TEXT | |
| issue | TEXT | |
| status | TEXT | |

There is a one-to-many relationship between
students and tickets.

I separated student information from ticket
information to avoid storing the same student
details repeatedly.



## 4. Tool Design

The agent has access to four Python functions.

| Function | Implementation |
|---|---|
| search_tickets | SQL SELECT and WHERE |
| get_student_tickets | SQL JOIN |
| search_by_keyword | Python linear search |
| count_tickets | SQL GROUP BY and COUNT |

Each function has a specific responsibility.
The functions can also be tested independently
from the AI model.

Parameterized SQL queries are used instead of
directly inserting user input into SQL statements.

## 5. Agentic Workflow

I use Gemini's automatic function 
to select and execute Python functions.

For example, when a user asks:

"Investigate the most common IT issue."

The agent can:

1. Call count_tickets().
2. Identify the category with the most tickets.
3. Call search_tickets() with that category.
4. Review the returned ticket information.
5. Generate findings and recommendations.

The sequence of tool calls is not hardcoded in this mini project.
The model determines which tools to use based on the request and previous tool results.

Tool execution logs are printed in the terminal
to make the process easier to observe and debug.

## 6. Algorithm and Performance

The keyword search function uses linear search.

It goes through each ticket and checks whether
the issue description contains the given keyword.

Time complexity: O(n), assuming bounded text length.

Space complexity: O(n), because the function loads
the ticket records and stores matching results.

Linear search is enough for the current small
dataset. However, loading every record into Python
would become inefficient as the database grows.

## 7. Testing

I manually tested the agent using different
questions to check whether it selected the
appropriate tools.

I also created automated tests using pytest for:

- Category search
- Student ticket search
- Keyword search
- Ticket statistics
- Nonexistent categories
- Nonexistent students
- Case-insensitive searching

The database tests do not require an AI API call.

## 8. Current Limitations

- The database contains a small simulated dataset.
- Keyword search only matches literal text.
- Each request starts a new chat session.
- Student searches use first names, which may
  not uniquely identify a student.
- The AI may generate unverified recommendations.
- The application depends on an external API.
- The current interface is command-line based.
- Authentication is not implemented.

## 9. Potential Improvements

### 9.1 Search Optimization

For a larger database, I would add indexes to
frequently queried columns such as student_id
and category.

I would also consider SQLite Full-Text Search
instead of retrieving every ticket into Python.

This would reduce unnecessary data retrieval
and improve search performance.

### 9.2 Verified Knowledge Base

Currently, the agent can retrieve historical
tickets, but it does not have a verified source
of troubleshooting instructions.

I would add a knowledge base containing common
issues and approved solutions.

The agent could search this knowledge base before
providing recommendations, reducing the chance
of generating incorrect technical advice.

### 9.3 More Control Over the Agent

The current implementation uses Gemini's
automatic function calling.

In a future version, I would implement a more
explicit agent execution loop to control:

- Tool selection and argument validation
- Maximum number of tool calls
- Retry attempts
- Execution time
- Tool execution history

This would make the agent easier to monitor
and debug.

### 9.4 Conversation Memory

Currently, each question is handled separately.

Maintaining conversation history would allow
users to ask follow-up questions such as:

"Which of those tickets are still open?"

The agent would be able to understand the
previous context without requiring the user
to repeat the entire question.

### 9.5 Web Application

A future version could use React for the frontend
and FastAPI for the backend.

The web interface could include:

- An interactive chat interface
- Ticket search and filtering
- Ticket statistics
- Agent execution history

The existing Python tools could be reused
without rewriting the core application logic.

### 9.6 Security and Reliability

Before using real customer or student data,
I would add authentication and role-based
access control.

I would also improve API error handling,
use isolated test databases, and mock API
responses for automated agent testing.

Sensitive information should not be sent
to an external AI service without appropriate
privacy controls.

## 10. Potential Application to ADT

Although this mini project focuses on campus IT
support, a similar approach could be applied
to (maybe) customer support and device troubleshooting.

For example, an agent could:

- Search historical device issues.
- Identify recurring connectivity problems.
- Retrieve relevant troubleshooting instructions.
- Summarize findings for support engineers.
- Recommend which issues require further review.

The agent would assist engineers rather than
automatically making changes to customer
accounts or security devices.

## 11. Conclusion

This project was an opportunity to combine
Python, SQL, searching algorithms, software
testing, and agentic AI in one application.

The current version is a working prototype.
With additional data, better search methods,
and stronger reliability controls, the same
design could support more complex workflows.

This project uses simulated data and is not
affiliated with UF or ADT.
