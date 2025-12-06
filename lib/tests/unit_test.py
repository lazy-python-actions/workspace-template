import pytest

from lazy_python_lib import logger


def test_foo():
    msg = logger.log("hi")
    assert msg == "info: hi"
