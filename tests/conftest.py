import os
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# resume_tailor builds an OpenAI client at import time and needs some key.
# Always overwrite it so a real key on this machine is never used by the tests.
os.environ["OPENAI_API_KEY"] = "test-dummy-not-a-real-key"

import resume_tailor  # noqa: E402


@pytest.fixture(autouse=True)
def fake_client(monkeypatch):
    """Replace the OpenAI client in every test, so no test can reach the API."""
    client = MagicMock()
    monkeypatch.setattr(resume_tailor, "client", client)
    return client
