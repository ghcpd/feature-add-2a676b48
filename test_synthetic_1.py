"""Synthetic tests for Unicode identifier handling in Jinja2 templates.

These tests verify that Jinja2 correctly recognizes Unicode identifiers
in template expressions, covering both common non-ASCII letters and
edge-case scripts.
"""

import pytest

from jinja2 import Environment, TemplateSyntaxError


@pytest.fixture
def env():
    return Environment()


class TestUnicodeVariableNames:
    """Test that templates can use non-ASCII Unicode variable names."""

    def test_german_umlauts_in_variable(self, env):
        """Variable names with German umlauts like ö should be valid."""
        tmpl = env.from_string("{{ größe }}")
        result = tmpl.render(größe="large")
        assert result == "large"

    def test_french_accented_variable(self, env):
        """Variable names with French accented characters should work."""
        tmpl = env.from_string("{{ café }}")
        result = tmpl.render(café="espresso")
        assert result == "espresso"

    def test_japanese_variable_name(self, env):
        """CJK characters should be valid identifier names."""
        tmpl = env.from_string("{{ 名前 }}")
        result = tmpl.render(名前="Tanaka")
        assert result == "Tanaka"

    def test_single_hiragana_variable(self, env):
        """A single hiragana character should be a valid identifier."""
        tmpl = env.from_string("{{ き }}")
        result = tmpl.render(き="value")
        assert result == "value"

    def test_mixed_ascii_and_unicode_variable(self, env):
        """Variables mixing ASCII and non-ASCII letters should work."""
        tmpl = env.from_string("{{ föö }}")
        result = tmpl.render(föö="bar")
        assert result == "bar"

    def test_cyrillic_variable(self, env):
        """Cyrillic variable names should be recognized."""
        tmpl = env.from_string("{{ привет }}")
        result = tmpl.render(привет="hello")
        assert result == "hello"

    def test_unicode_in_for_loop(self, env):
        """Unicode identifiers should work in control structures."""
        tmpl = env.from_string("{% for элемент in список %}{{ элемент }}{% endfor %}")
        result = tmpl.render(список=["a", "b"])
        assert result == "ab"

    def test_unicode_in_set_block(self, env):
        """Unicode identifiers should work in set statements."""
        tmpl = env.from_string("{% set größe = 42 %}{{ größe }}")
        result = tmpl.render()
        assert result == "42"

    def test_unicode_variable_in_conditional(self, env):
        """Unicode variable names should work in if conditions."""
        tmpl = env.from_string("{% if wählen %}yes{% endif %}")
        result = tmpl.render(wählen=True)
        assert result == "yes"

    def test_multiple_unicode_variables_in_expression(self, env):
        """Multiple Unicode variable names in one expression."""
        tmpl = env.from_string("{{ länge + breite }}")
        result = tmpl.render(länge=10, breite=5)
        assert result == "15"


class TestUnicodeIdentifierLexing:
    """Test that the lexer correctly tokenizes Unicode identifiers."""

    def test_umlaut_does_not_raise_syntax_error(self, env):
        """Parsing a template with ö in variable name must not raise."""
        # This should parse without error
        env.from_string("{{ böse }}")

    def test_accented_e_as_variable(self, env):
        """Accented latin letters are valid identifier characters."""
        env.from_string("{{ résumé }}")

    def test_chinese_characters_as_identifier(self, env):
        """Chinese characters should be valid identifiers."""
        tmpl = env.from_string("{{ 测试 }}")
        assert tmpl.render(测试="test") == "test"

    def test_korean_characters_as_identifier(self, env):
        """Korean characters should be valid identifiers."""
        tmpl = env.from_string("{{ 이름 }}")
        assert tmpl.render(이름="name") == "name"

    def test_arabic_characters_as_identifier(self, env):
        """Arabic characters should be valid identifiers."""
        tmpl = env.from_string("{{ اسم }}")
        assert tmpl.render(اسم="name") == "name"
