import pytest

from src.agent import list_pipeline_logs, read_pipeline_log
from src.database_tools import check_transaction_id
from src.setup_database import create_database


# Test 1: Check whether logs are discovered
def test_list_pipeline_logs():
    logs = list_pipeline_logs()

    assert "missing_file.log" in logs
    assert "schema_mismatch.log" in logs
    assert "duplicate_key.log" in logs


# Test 2: Verify log contents
def test_read_pipeline_log():
    log = read_pipeline_log("schema_mismatch.log")

    assert "ValueError" in log
    assert "unknown" in log


# Test 3: Prevent unauthorized file access
def test_invalid_log_path():
    result = read_pipeline_log("../.env")

    assert "Error:" in result


# Test 4: Verify existing transaction
def test_existing_transaction():
    create_database()

    result = check_transaction_id("TXN-101")

    assert result["found"] is True
    assert result["customer_id"] == 1
    assert result["amount"] == 500.0


# Test 5: Verify nonexistent transaction
def test_missing_transaction():
    create_database()

    result = check_transaction_id("TXN-999")

    assert result["found"] is False
