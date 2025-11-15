# tests/praktikum_test.py
from praktikum import main


def test_main_runs_without_errors(capsys):
    # Просто проверяем, что основной сценарий выполняется без исключений
    main()
    captured = capsys.readouterr()
    assert "Price:" in captured.out
