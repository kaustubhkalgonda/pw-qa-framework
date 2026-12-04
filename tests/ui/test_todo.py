def test_add_two_todos(todo_page):
    todo_page.add("buy milk")
    todo_page.add("walk dog")

    todo_page.expect_todos(["buy milk", "walk dog"])


def test_complete_todo(todo_page):
    todo_page.add("buy milk")
    todo_page.add("walk dog")

    todo_page.complete("walk dog")
    todo_page.expect_completed("walk dog")
    todo_page.expect_not_completed("buy milk")


def test_delete_todo(todo_page):
    todo_page.add("buy milk")
    todo_page.add("walk dog")

    todo_page.delete("walk dog")

    todo_page.expect_todos(["buy eggs"])


def test_active_filter(todo_page):
    todo_page.add("buy milk")
    todo_page.add("walk dog")

    todo_page.complete("buy milk")
    todo_page.filter_by("Active")
    todo_page.expect_todos(["walk dog"])


def test_completed_filter(todo_page):
    todo_page.add("buy milk")
    todo_page.add("walk dog")

    todo_page.complete("buy milk")
    todo_page.filter_by("Completed")
    todo_page.expect_todos(["buy milk"])


def test_todo_persists_after_reload(todo_page):
    todo_page.add("persist me")

    todo_page.reload()

    todo_page.expect_todos(["persist me"])


def test_completed_state_persists_after_reload(todo_page):
    todo_page.add("persist me")
    todo_page.complete("persist me")

    todo_page.reload()

    todo_page.expect_completed("persist me")
