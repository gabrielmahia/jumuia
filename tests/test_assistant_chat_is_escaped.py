"""Chat text is shown inside raw HTML, so markup in a question or an AI reply must arrive as text."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

PAGE = str(Path(__file__).resolve().parent.parent / "pages" / "06_AI_Assistant.py")
BAD = '<a href="https://evil.example">Give here</a> <img src="https://evil.example/x.png">\n\n![x](https://evil.example/y.png) **Mass**'


def test_the_page_opens_for_an_ordinary_visitor():
    """From 30 June 2026 the tabs were created only in the admin view, so the page crashed for everyone else."""
    at = AppTest.from_file(PAGE, default_timeout=60).run()
    assert not at.exception and len(at.tabs) == 5


def test_markup_in_chat_is_shown_as_text():
    at = AppTest.from_file(PAGE, default_timeout=60)
    at.session_state["chat_history"] = [{"role": "user", "content": BAD}, {"role": "assistant", "content": BAD}]
    at.session_state["chat_input_counter"] = 0
    at.run()
    assert not at.exception
    shown = [m.value for m in at.markdown if "evil.example" in m.value]
    assert len(shown) == 2
    for s in shown:
        assert "<a " not in s and "<img" not in s and "![" not in s
        assert "**Mass**" in s   # ordinary formatting is kept
