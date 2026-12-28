from redaction import scan


def test_finds_only_the_covered_text():
    found = [run["text"] for page in scan("sample.pdf") for run in page["runs"]]
    assert found == ["Jordan Example", "DEMO-4821-ZX"]
