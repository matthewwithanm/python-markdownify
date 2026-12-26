import subprocess
import sys

import pytest


@pytest.mark.parametrize('width', ['0', '-4'])
@pytest.mark.parametrize('html', ['<p>one two three</p>', ''])
def test_cli_rejects_nonpositive_width_when_wrapping(width, html):
    result = subprocess.run(
        [sys.executable, '-m', 'markdownify.main', '--wrap', '--wrap-width', width],
        input=html, capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert '--wrap-width must be a positive integer when --wrap is used' in result.stderr
    assert 'Traceback' not in result.stderr
    assert result.stdout == ''


@pytest.mark.parametrize('options, expected', [
    (['--wrap', '--wrap-width', '7'], 'one two\nthree\n'),
    (['--wrap-width', '0'], 'one two three\n'),
])
def test_cli_wrap_width_preserves_valid_and_inactive_options(options, expected):
    result = subprocess.run(
        [sys.executable, '-m', 'markdownify.main', *options],
        input='<p>one two three</p>', capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert result.stdout == expected
    assert result.stderr == ''
