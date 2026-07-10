import os
from utils.hf_client import HFClient


def test_hf_client_init():
    os.environ["HF_TOKEN"] = "test_token"
    client = HFClient()
    assert hasattr(client, "generate")