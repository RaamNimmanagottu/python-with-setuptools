from textstats import count_text, top_words
from textstats.cli import main


def test_count_text():
    stats = count_text("hello world\nsecond line\n")
    assert stats == {"lines": 2, "words": 4, "chars": 24}


def test_top_words_skips_stopwords():
    text = "the cat and the dog and the cat"
    assert top_words(text, 2) == [("cat", 2), ("dog", 1)]


def test_top_words_keeps_stopwords_when_asked():
    text = "the cat the"
    assert top_words(text, 1, skip_stopwords=False) == [("the", 2)]


def test_cli(tmp_path, capsys):
    f = tmp_path / "sample.txt"
    f.write_text("python python packaging\n", encoding="utf-8")
    assert main([str(f), "--top", "1"]) == 0
    out = capsys.readouterr().out
    assert "Words: 3" in out
    assert "python" in out
