from playwright.sync_api import Page, expect


class TodoPage:
    URL = "https://demo.playwright.dev/todomvc"

    def __init__(self, page: Page):
        self.page = page
        self.new_todo = page.get_by_placeholder("What needs to be done?")
        self.titles = page.get_by_test_id("todo-title")

    def open(self):
        self.page.goto(self.URL)

    def add(self, text: str):
        self.new_todo.fill(text)
        self.new_todo.press("Enter")

    def expect_todos(self, texts: list[str]):
        expect(self.titles).to_have_text(texts)

    def complete(self, text: str):
        self._row(text).get_by_role("checkbox").check()

    def delete(self, text: str):
        item = self._row(text)
        item.hover()
        item.get_by_role("button", name="Delete").click()

    def expect_completed(self, text: str):
        expect(self._row(text).get_by_role("checkbox")).to_be_checked()

    def expect_not_completed(self, text: str):
        expect(self._row(text).get_by_role("checkbox")).not_to_be_checked()

    def filter_by(self, name: str):
        self.page.get_by_role("link", name= name, exact=True).click()

    def reload(self):
        self.page.reload()

    def _row(self, text: str):
        return self.page.get_by_test_id("todo-item").filter(has_text=text)
