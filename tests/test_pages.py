"""Scripts live once, under examples/, and every one of them is used."""

import re

import pages


def test_no_script_is_pasted_into_a_page() -> None:
    pasted = [
        f"{page.name}: {m[1]}"
        for page in pages.modules().values()
        for m in re.finditer(r"^cat >>? *(\S+) *<< *'?\w+'?\n(?!include::example\$)", page.read_text(), re.M)
    ]
    assert not pasted, f"move these to {pages.EXAMPLES} and include them: {pasted}"


def test_every_example_is_used() -> None:
    text = "".join(p.read_text() for p in pages.PAGES.glob("*.adoc"))
    used = set(re.findall(r"include::example\$(\S+?)\[", text))
    present = {
        str(f.relative_to(pages.EXAMPLES))
        for d in pages.EXAMPLES.glob("[0-9][0-9]")
        for f in d.rglob("*")
        if f.is_file() and f.name != ".DS_Store"
    }
    assert not present - used, "examples no page includes"
    assert not {u for u in used if not (pages.EXAMPLES / u).is_file()}, "includes with no file"
