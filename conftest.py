import pytest, httpx
from playwright.sync_api import Page
from pages.todo_page import TodoPage


@pytest.fixture
def todo_page(page: Page):
    todo = TodoPage(page)
    todo.open()
    return todo

@pytest.fixture
def api_client():
    with httpx.Client(base_url="https://jsonplaceholder.typicode.com") as client:
        yield client