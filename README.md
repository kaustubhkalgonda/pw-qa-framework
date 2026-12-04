![Tests](https://github.com/kaustubhkalgonda/pw-qa-framework/actions/workflows/tests.yml/badge.svg)

# pw-qa-framework

A small test automation framework built with **Playwright (Python)** and **pytest**. It tests the public [TodoMVC demo app](https://demo.playwright.dev/todomvc).

I built it to practise modern web UI automation and framework design, coming from a Selenium/Java background.

## What it demonstrates

- **Page Object Model**: selectors and actions live in `pages/`, so tests read as user intent.
- **User-facing locators**: `get_by_role`, `get_by_placeholder` and `get_by_test_id`, with no brittle CSS or XPath.
- **Locator scoping and filtering**: row-level actions use `filter(has_text=...)` and chaining, with no `.nth()`.
- **Web-first assertions**: `expect(...)` auto-retries, so there are no `sleep()` calls.
- **Positive and negative checks**: a test confirms the intended change and that neighbouring items are unaffected.
- **Fixtures**: a shared `todo_page` fixture in `conftest.py` removes repeated setup.
- **Failure diagnostics**: traces and screenshots are kept automatically when a test fails.

## Project layout

```
pages/          Page Objects (TodoPage)
tests/          Test files
conftest.py     Shared fixtures
pytest.ini      pytest and Playwright options
requirements.txt
```

## Setup

Requires Python 3.10 or later.

```bash
git clone https://github.com/kaustubhkalgonda/pw-qa-framework.git
cd pw-qa-framework

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
```

## Running the tests

```bash
pytest -v                                  # all tests
pytest tests/test_todo.py::test_delete_todo  # a single test
pytest -k filter                           # tests whose name contains "filter"
pytest --headed --slowmo 500               # watch the browser
```

## Debugging a failure

On failure, pytest saves a screenshot and a Playwright trace in `test-results/`.

```bash
playwright show-trace test-results/<test-folder>/trace.zip
```

The trace viewer shows each action, DOM snapshots, network calls and console output.

## What is covered

| Test | Behaviour |
|---|---|
| `test_add_two_todos` | Adding todos shows them in order |
| `test_complete_todo` | Completing one todo checks it and leaves the other unchecked |
| `test_delete_todo` | Deleting a todo removes only that one |
| `test_active_filter` | The Active filter hides completed todos |
| `test_completed_filter` | The Completed filter shows only completed todos |
| `test_todo_persists_after_reload` | Todos survive a page reload |
| `test_completed_state_persists_after_reload` | Completed state survives a page reload |

## Roadmap

- [x] API tests with `httpx`, including JSON-schema contract checks
- [x] Allure reporting
- [x] Screenshot attached to Allure on UI test failure
- [x] GitHub Actions CI (Chromium)
- [ ] Allure steps and feature/story labels
- [ ] Attach Playwright trace to Allure on failure
- [ ] Multi-browser CI matrix (Firefox and WebKit)
- [ ] Publish the Allure HTML report to GitHub Pages
- [ ] Docker image for a reproducible test run
- [ ] Parallel execution with `pytest-xdist`
