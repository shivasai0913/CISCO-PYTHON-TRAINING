import pytest
from app import get_operation

def test_demo1():
    assert get_operation('<a href="http://example.com">http://example.com</a>') == "http"
def test_demo2():
    assert get_operation('<a href="https://example.com">https://example.com</a>') == "https"