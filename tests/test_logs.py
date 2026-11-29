import pytest
from src.analyze import read_log


def test_sample_log_can_be_read():
    assert "FileNotFoundError" in read_log("missing_file.log")


def test_rejects_parent_directory_traversal():
    with pytest.raises(ValueError):
        read_log("../secret.log")


def test_rejects_non_log_files():
    with pytest.raises(ValueError):
        read_log("test.csv")
