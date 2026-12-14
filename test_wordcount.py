import wordcount


def test_count_words():
    assert wordcount.count_words("") == 0
    assert wordcount.count_words("  one two\nthree\tfour  ") == 4


def test_main_prints_count(tmp_path, capsys):
    f = tmp_path / "a.txt"
    f.write_text("hello brave new world\nagain\n")
    assert wordcount.main([str(f)]) == 0
    assert capsys.readouterr().out.strip() == "5"


def test_main_missing_file(tmp_path, capsys):
    assert wordcount.main([str(tmp_path / "nope.txt")]) == 1
    assert "nope.txt" in capsys.readouterr().err


def test_main_usage(capsys):
    assert wordcount.main([]) == 2
