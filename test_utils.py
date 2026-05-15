import pytest
from utils import slugify

def test_slugify_basic():
    """Test basic slugify functionality"""
    assert slugify("Hello World") == "hello-world"

def test_slugify_multiple_spaces():
    """Test slugify with multiple spaces"""
    assert slugify("Hello  World   Test") == "hello--world---test"

def test_slugify_already_lowercase():
    """Test slugify with already lowercase text"""
    assert slugify("hello-world") == "hello-world"

def test_slugify_empty_string():
    """Test slugify with empty string"""
    assert slugify("") == ""

def test_slugify_with_special_characters():
    """Test slugify with special characters"""
    assert slugify("Hello, World!") == "hello,-world!"

def test_slugify_with_numbers():
    """Test slugify with numbers"""
    assert slugify("Version 2.0") == "version-2.0"