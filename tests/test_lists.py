from .utils import md


nested_uls = """
    <ul>
        <li>1
            <ul>
                <li>a
                    <ul>
                        <li>I</li>
                        <li>II</li>
                        <li>III</li>
                    </ul>
                </li>
                <li>b</li>
                <li>c</li>
            </ul>
        </li>
        <li>2</li>
        <li>3</li>
    </ul>"""

nested_ols = """
    <ol>
        <li>1
            <ol>
                <li>a
                    <ol>
                        <li>I</li>
                        <li>II</li>
                        <li>III</li>
                    </ol>
                </li>
                <li>b</li>
                <li>c</li>
            </ol>
        </li>
        <li>2</li>
        <li>3</li>
    </ul>"""


def test_ol():
    assert md('<ol><li>a</li><li>b</li></ol>') == '\n\n1. a\n2. b\n'
    assert md('<ol><!--comment--><li>a</li><span/><li>b</li></ol>') == '\n\n1. a\n2. b\n'
    assert md('<ol start="3"><li>a</li><li>b</li></ol>') == '\n\n3. a\n4. b\n'
    assert md('foo<ol start="3"><li>a</li><li>b</li></ol>bar') == 'foo\n\n3. a\n4. b\n\nbar'
    assert md('<ol start="-1"><li>a</li><li>b</li></ol>') == '\n\n1. a\n2. b\n'
    assert md('<ol start="foo"><li>a</li><li>b</li></ol>') == '\n\n1. a\n2. b\n'
    assert md('<ol start="1.5"><li>a</li><li>b</li></ol>') == '\n\n1. a\n2. b\n'
    assert md('<ol start="1234"><li><p>first para</p><p>second para</p></li><li><p>third para</p><p>fourth para</p></li></ol>') == '\n\n1234. first para\n\n      second para\n1235. third para\n\n      fourth para\n'


def test_reversed_ol():
    html = '<ol reversed><li>three</li><li>two</li><li>one</li></ol>'
    assert md(html) == '\n\n* 3\\. three\n* 2\\. two\n* 1\\. one\n'


def test_reversed_ol_leading_blocks():
    html = '<ol reversed><li><pre>a</pre><p>after</p></li><li><div><h3>Title</h3></div></li></ol>'
    assert md(html) == '\n\n* 2\\.\n\n  ```\n  a\n  ```\n\n  after\n* 1\\.\n\n  ### Title\n'


def test_reversed_ol_start():
    html = '<ol reversed start="1"><li>first</li><li>second</li><li>third</li></ol>'
    assert md(html, bullets='-') == '\n\n- 1\\. first\n- 0\\. second\n- -1\\. third\n'


def test_reversed_ol_value():
    html = '<ol reversed start="8"><li>A</li><li value="4">B</li><li>C</li></ol>'
    assert md(html) == '\n\n* 8\\. A\n* 4\\. B\n* 3\\. C\n'


def test_reversed_ol_invalid_numbers():
    html = '<ol reversed start="bad"><li>A</li><li value="1.5">B</li></ol>'
    assert md(html) == '\n\n* 2\\. A\n* 1\\. B\n'


def test_reversed_ol_nested_contents():
    html = '<ol reversed><li><strong>A</strong><ol><li>child</li></ol></li><!-- gap --><li>B</li></ol>'
    assert md(html) == '\n\n* 2\\. **A**\n  1. child\n* 1\\. B\n'


def test_nested_ols():
    assert md(nested_ols) == '\n\n1. 1\n   1. a\n      1. I\n      2. II\n      3. III\n   2. b\n   3. c\n2. 2\n3. 3\n'


def test_ul():
    assert md('<ul><li>a</li><li>b</li></ul>') == '\n\n* a\n* b\n'
    assert md("""<ul>
     <li>
             a
     </li>
     <li> b </li>
     <li>   c
     </li>
 </ul>""") == '\n\n* a\n* b\n* c\n'
    assert md('<ul><li><p>first para</p><p>second para</p></li><li><p>third para</p><p>fourth para</p></li></ul>') == '\n\n* first para\n\n  second para\n* third para\n\n  fourth para\n'


def test_inline_ul():
    assert md('<p>foo</p><ul><li>a</li><li>b</li></ul><p>bar</p>') == '\n\nfoo\n\n* a\n* b\n\nbar\n\n'
    assert md('foo<ul><li>bar</li></ul>baz') == 'foo\n\n* bar\n\nbaz'


def test_nested_uls():
    """
    Nested ULs should alternate bullet characters.

    """
    assert md(nested_uls) == '\n\n* 1\n  + a\n    - I\n    - II\n    - III\n  + b\n  + c\n* 2\n* 3\n'


def test_bullets():
    assert md(nested_uls, bullets='-') == '\n\n- 1\n  - a\n    - I\n    - II\n    - III\n  - b\n  - c\n- 2\n- 3\n'


def test_li_text():
    assert md('<ul><li>foo <a href="#">bar</a></li><li>foo bar  </li><li>foo <b>bar</b>   <i>space</i>.</ul>') == '\n\n* foo [bar](#)\n* foo bar\n* foo **bar** *space*.\n'
