"""Unit tests for utility functions."""
import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from utils.core import (
    validate_email,
    slugify,
    truncate,
    capitalize_words,
    remove_duplicates
)


class TestValidateEmail:
    """Tests for validate_email function."""

    def test_valid_email(self):
        assert validate_email("user@example.com") is True
        assert validate_email("user.name@example.co.uk") is True
        assert validate_email("user+tag@example.org") is True

    def test_invalid_email(self):
        assert validate_email("") is False
        assert validate_email("notanemail") is False
        assert validate_email("missing@domain") is False
        assert validate_email("@nodomain.com") is False
        assert validate_email("spaces in@email.com") is False

    def test_email_edge_cases(self):
        assert validate_email(None) is False
        assert validate_email(123) is False
        assert validate_email("a@b.c") is False


class TestSlugify:
    """Tests for slugify function."""

    def test_basic_slugify(self):
        assert slugify("Hello World") == "hello-world"
        assert slugify("Python Programming") == "python-programming"

    def test_special_characters(self):
        assert slugify("Hello, World!") == "hello-world"
        assert slugify("Test@#$%^&*()") == "test"

    def test_unicode_characters(self):
        assert slugify("café") == "cafe"
        assert slugify("naïve") == "naive"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"
        assert slugify("  leading and trailing  ") == "leading-and-trailing"

    def test_slugify_edge_cases(self):
        assert slugify("") == ""
        assert slugify(None) == ""
        assert slugify(123) == ""
        assert slugify("   ") == ""


class TestTruncate:
    """Tests for truncate function."""

    def test_basic_truncate(self):
        assert truncate("Hello World", 8) == "Hello..."
        assert truncate("Hello World", 5) == "He..."

    def test_no_truncation_needed(self):
        assert truncate("Hi", 10) == "Hi"
        assert truncate("Hello", 5) == "Hello"

    def test_custom_suffix(self):
        assert truncate("Hello World", 10, "..") == "Hello Wo.."
        assert truncate("Hello World", 7, "..") == "Hello.."

    def test_suffix_longer_than_length(self):
        assert truncate("Hello", 3, "...") == "..."
        assert truncate("Hello", 2, "***") == "**"

    def test_truncate_edge_cases(self):
        assert truncate("", 5) == ""
        assert truncate(None, 5) == ""
        assert truncate("Hello", -1) == ""
        assert truncate("Hello", 0) == ""


class TestCapitalizeWords:
    """Tests for capitalize_words function."""

    def test_basic_capitalize(self):
        assert capitalize_words("hello world") == "Hello World"
        assert capitalize_words("python programming") == "Python Programming"

    def test_mixed_case(self):
        assert capitalize_words("HELLO WORLD") == "Hello World"
        assert capitalize_words("hElLo WoRlD") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"
        assert capitalize_words("python") == "Python"

    def test_capitalize_edge_cases(self):
        assert capitalize_words("") == ""
        assert capitalize_words(None) == ""
        assert capitalize_words(123) == ""
        assert capitalize_words("   ") == ""


class TestRemoveDuplicates:
    """Tests for remove_duplicates function."""

    def test_basic_duplicates(self):
        assert remove_duplicates([1, 2, 3, 2, 1]) == [1, 2, 3]
        assert remove_duplicates(['a', 'b', 'a', 'c']) == ['a', 'b', 'c']

    def test_no_duplicates(self):
        assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
        assert remove_duplicates(['a', 'b', 'c']) == ['a', 'b', 'c']

    def test_all_duplicates(self):
        assert remove_duplicates([1, 1, 1]) == [1]
        assert remove_duplicates(['a', 'a', 'a']) == ['a']

    def test_empty_list(self):
        assert remove_duplicates([]) == []

    def test_remove_duplicates_edge_cases(self):
        assert remove_duplicates(None) == []
        assert remove_duplicates("not a list") == []
        assert remove_duplicates(123) == []

    def test_preserves_order(self):
        assert remove_duplicates([3, 1, 2, 1, 3]) == [3, 1, 2]
        assert remove_duplicates(['d', 'a', 'b', 'a']) == ['d', 'a', 'b']