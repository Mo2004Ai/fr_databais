# fr_databais# 
PostgreSQL Database Management System (GUI)

A robust desktop application built with Python and Tkinter for managing a PostgreSQL database. This tool provides a user-friendly interface to perform standard CRUD (Create, Read, Update, and Delete) operations, utilizing Pandas for efficient data handling.

## Key Features
* **Secure Database Connection:** A login page that requires your PostgreSQL password before accessing the main system.
* **Full CRUD Functionality:** Support for inserting, viewing, updating, and deleting records in the database.
* **Centered User Interface:** A clean layout where all buttons and input fields are perfectly centered in the window.
* **Data Organization:** Uses Pandas DataFrames to fetch and organize database records for display.
* **Error Handling:** Real-time feedback through pop-up messages for successful operations and detailed error reporting.

## Technologies Used
* **Python 3.x:** Primary programming language.
* **Tkinter:** Standard GUI library for Python.
* **PostgreSQL:** Relational database management system.
* **Psycopg2:** PostgreSQL adapter for Python.
* **Pandas:** Data analysis and manipulation library.

## Project Structure
* `guii.py`: The main entry point containing the UI logic and page navigation.
* `deff.py`: Contains the business logic and database operation functions.
* `stap.py`: Handles database connection settings and password configuration.
* `database.sql`: SQL script to set up the required table schema.
* `requirements.txt`: List of Python dependencies for the project.

## Installation and Setup

### 1. Install Dependencies
Navigate to the project directory and run:
```bash
pip install -r requirements.txt
