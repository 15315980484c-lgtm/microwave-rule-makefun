"""Checks for the microwave rule entry; runnable directly."""

from main import LINE


def test_line() -> None:
    assert isinstance(LINE, str) and LINE.strip() == LINE
    assert 0 < len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert "microwave" in LINE.lower()
    assert "please" in LINE.lower()


if __name__ == "__main__":
    test_line()
    print(f"ok: {len(LINE)} chars, single line")
