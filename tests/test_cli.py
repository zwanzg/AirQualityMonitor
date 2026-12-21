from air_quality_monitor.cli import display_main_menu, run_cli


def test_display_main_menu(capsys):
    display_main_menu()
    captured = capsys.readouterr()

    assert "AIR QUALITY MONITOR" in captured.out
    assert "Monitorizare și status" in captured.out
    assert "Sesizări fără răspuns: 0" in captured.out
    assert "Ieșire" in captured.out


def test_run_cli_exit(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "0")

    run_cli()

    captured = capsys.readouterr()
    assert "La revedere!" in captured.out


def test_run_cli_invalid_option(monkeypatch, capsys):
    inputs = iter(["abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    run_cli()

    captured = capsys.readouterr()
    assert "Opțiune invalidă." in captured.out


def test_run_cli_menu_options(monkeypatch, capsys):
    inputs = iter(["1", "2", "3", "4", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    run_cli()

    captured = capsys.readouterr()

    assert "Monitorizare și status" in captured.out
    assert "Sesizări" in captured.out
    assert "Sesizări fără răspuns" in captured.out
    assert "Setări" in captured.out