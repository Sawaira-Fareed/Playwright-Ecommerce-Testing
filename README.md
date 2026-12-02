# E-commerce Website Testing (Playwright Python + POM)

Automated end-to-end test suite for SauceDemo (https://www.saucedemo.com/) built with Python, pytest, pytest-playwright, and the Page Object Model (POM).

## Setup & Execution
    pip install -r requirements.txt
    playwright install chromium
    python -m pytest

## Discovering Locators with Codegen
    playwright codegen --target=python-pytest https://www.saucedemo.com/
