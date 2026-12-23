"""
Test whitelisting/blacklisting of specific tags.

"""

import pytest

from markdownify import MarkdownConverter, markdownify, LSTRIP, RSTRIP, STRIP, STRIP_ONE
from .utils import md


def test_strip():
    text = md('<a href="https://github.com/matthewwithanm">Some Text</a>', strip=['a'])
    assert text == 'Some Text'


def test_do_not_strip():
    text = md('<a href="https://github.com/matthewwithanm">Some Text</a>', strip=[])
    assert text == '[Some Text](https://github.com/matthewwithanm)'


def test_convert():
    text = md('<a href="https://github.com/matthewwithanm">Some Text</a>', convert=['a'])
    assert text == '[Some Text](https://github.com/matthewwithanm)'


def test_do_not_convert():
    text = md('<a href="https://github.com/matthewwithanm">Some Text</a>', convert=[])
    assert text == 'Some Text'


def test_strip_document():
    assert markdownify("<p>Hello</p>") == "Hello"  # test default of STRIP
    assert markdownify("<p>Hello</p>", strip_document=LSTRIP) == "Hello\n\n"
    assert markdownify("<p>Hello</p>", strip_document=RSTRIP) == "\n\nHello"
    assert markdownify("<p>Hello</p>", strip_document=STRIP) == "Hello"
    assert markdownify("<p>Hello</p>", strip_document=None) == "\n\nHello\n\n"


def test_strip_document_with_convert():
    html = "<p><b>Hello</b> <a href='https://example.com'>world</a></p>"
    assert markdownify(html, convert=['p', 'b']) == "**Hello** world"
    assert markdownify("<p>Hello</p>", convert=['p']) == "Hello"
    assert markdownify("<p>Hello</p>", convert=['p'], strip_document=LSTRIP) == "Hello\n\n"
    assert markdownify("<p>Hello</p>", convert=['p'], strip_document=RSTRIP) == "\n\nHello"
    assert markdownify("<p>Hello</p>", convert=['p'], strip_document=STRIP) == "Hello"
    assert markdownify("<p>Hello</p>", convert=['p'], strip_document=None) == "\n\nHello\n\n"
    assert markdownify("\n\nHello\n\n", convert=[]) == "Hello"
    assert markdownify("\n\nHello\n\n", convert=[], strip_document=None) == "\nHello\n"
    with pytest.raises(ValueError, match="Invalid value for strip_document"):
        markdownify("<p>Hello</p>", convert=['p'], strip_document="invalid")


def test_strip_document_with_custom_tag_filter():
    class OnlyParagraphsConverter(MarkdownConverter):
        def should_convert_tag(self, tag):
            return tag == 'p'

    assert OnlyParagraphsConverter().convert("<p><b>Hello</b></p>") == "Hello"
    assert OnlyParagraphsConverter(strip_document=None).convert("<p><b>Hello</b></p>") == "\n\nHello\n\n"


def test_custom_document_converter_with_convert():
    class CustomDocumentConverter(MarkdownConverter):
        def convert__document_(self, el, text, parent_tags):
            return "[%s]" % super().convert__document_(el, text, parent_tags)

    assert CustomDocumentConverter(convert=['p']).convert("<p>Hello</p>") == "[Hello]"


def test_strip_pre():
    assert markdownify("<pre>  \n  \n  Hello  \n  \n  </pre>") == "```\n  Hello\n```"
    assert markdownify("<pre>  \n  \n  Hello  \n  \n  </pre>", strip_pre=STRIP) == "```\n  Hello\n```"
    assert markdownify("<pre>  \n  \n  Hello  \n  \n  </pre>", strip_pre=STRIP_ONE) == "```\n  \n  Hello  \n  \n```"
    assert markdownify("<pre>  \n  \n  Hello  \n  \n  </pre>", strip_pre=None) == "```\n  \n  \n  Hello  \n  \n  \n```"


def bs4_options():
    assert markdownify("<p>Hello</p>", bs4_options="html.parser") == "Hello"
    assert markdownify("<p>Hello</p>", bs4_options=["html.parser"]) == "Hello"
    assert markdownify("<p>Hello</p>", bs4_options={"features": "html.parser"}) == "Hello"
