# Frontend Autotests (Playwright + Pytest)

This project contains frontend UI automated tests built with **Python**, **Pytest**, and **Playwright**.

---

## Requirements

- Python 3.10+
- pip

---

## How to Run Locally

### 1. Create and activate virtual environment

macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate

Windows:
python -m venv .venv
.venv\Scripts\activate

---

### 2. Install dependencies

pip install -r requirements.txt

---

### 3. Install Playwright browsers

playwright install

---

## Environment Variables

The project uses environment variables for authentication and base URL.

1. Rename `.env-example` to `.env`:
mv .env-example .env

2. Fill in the `.env` file:

USERNAME=your_username  
PASSWORD=your_password  
BASE_URL=https://your-base-url.com  

The `.env` file is required to run tests locally and should not be committed to version control.

---

## Running Tests

Run all tests:
pytest

Run a specific test file:
pytest tests/<file_name.py>

Run tests with verbose output:
pytest -v -s

---

## Notes

- Tests are implemented using the Page Object Model (POM).
- Each test runs in an isolated browser context.
- Browser and test fixtures are defined in `conftest.py`.
- Page Objects are located in `src/pages`.