import json
import os

from utils.config import TEST_DATA_DIR


def load_json(file_name):
    """Read a JSON file from the test_data folder."""
    with open(os.path.join(TEST_DATA_DIR, file_name)) as f:
        return json.load(f)


def get_test_data_path(file_name):
    """Full path to a file in the test_data folder (e.g. for file uploads)."""
    return os.path.join(TEST_DATA_DIR, file_name)
