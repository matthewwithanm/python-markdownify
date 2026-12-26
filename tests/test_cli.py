import io
import sys

from markdownify.main import main


def test_main_uses_current_argv(monkeypatch, tmp_path, capsys):
    source = tmp_path / 'input.html'
    source.write_text('<h1>Hello</h1>', encoding='utf-8')
    monkeypatch.setattr(sys, 'argv', ['markdownify', str(source), '--heading-style', 'atx'])

    main()

    assert capsys.readouterr().out == '# Hello\n'


def test_main_accepts_explicit_arguments(monkeypatch, tmp_path, capsys):
    source = tmp_path / 'input.html'
    source.write_text('<p>Hello</p>', encoding='utf-8')
    monkeypatch.setattr(sys, 'argv', ['markdownify', '--invalid-option'])

    main([str(source)])

    assert capsys.readouterr().out == 'Hello\n'


def test_main_empty_arguments_read_stdin(monkeypatch, capsys):
    monkeypatch.setattr(sys, 'argv', ['markdownify', '--invalid-option'])
    monkeypatch.setattr(sys, 'stdin', io.StringIO('<p>Hello</p>'))

    main([])

    assert capsys.readouterr().out == 'Hello\n'
