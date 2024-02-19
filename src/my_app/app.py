import my_app.another_file as f


def example_fn() -> str:
    return "result"


def example_untested_fn() -> int:
    return f.also_untested_fn()
