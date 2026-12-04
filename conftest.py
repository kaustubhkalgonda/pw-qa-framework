import pytest, httpx, allure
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

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG,
            )