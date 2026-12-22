from io import StringIO

import pytest

from markdownify.main import main


@pytest.mark.parametrize('args', [
    ['--strip', 'a', '--convert', 'b'],
    ['-c', '-s'],
])
def test_conflicting_tag_filters(args, capsys):
    with pytest.raises(SystemExit) as exc:
        main(args)
    assert exc.value.code == 2
    captured = capsys.readouterr()
    assert not captured.out
    assert '--strip' in captured.err
    assert '--convert' in captured.err


@pytest.mark.parametrize('args, expected', [
    (['--strip', 'b'], 'text'),
    (['--convert', 'b'], '**text**'),
    (['-s'], '**text**'),
    (['-c'], 'text'),
])
def test_single_tag_filter(args, expected, capsys, monkeypatch):
    monkeypatch.setattr('sys.stdin', StringIO('<b>text</b>'))
    main(args)
    assert capsys.readouterr().out == expected + '\n'
