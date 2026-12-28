from ai_learning_log import main


def test_main_print(capsys):
    main()
    output = capsys.readouterr().out
    assert "Hello" in output
