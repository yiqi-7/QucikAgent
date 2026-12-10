import json
import os
import sys
from pathlib import Path
from unittest.mock import patch
import unittest

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from agent_foundations.lab.openai_compat import (
    APIConfigurationError,
    OpenAICompatibleConfig,
    OpenAICompatibleModel,
    build_model_from_env,
)
from agent_foundations.lab import DeterministicModel


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


class OpenAICompatTests(unittest.TestCase):
    def test_missing_key_uses_offline_model(self):
        with patch.dict(os.environ, {"AI_API_KEY": "", "OPENAI_API_KEY": "", "AI_USE_MOCK": "", "AI_MODEL": "", "OPENAI_MODEL": ""}, clear=True):
            self.assertIsInstance(build_model_from_env(), DeterministicModel)

    def test_key_without_model_is_configuration_error(self):
        with patch.dict(os.environ, {"AI_API_KEY": "test-secret", "OPENAI_API_KEY": "", "AI_MODEL": "", "OPENAI_MODEL": ""}, clear=True):
            with self.assertRaises(APIConfigurationError):
                OpenAICompatibleConfig.from_env()

    def test_api_key_is_not_in_config_repr(self):
        config = OpenAICompatibleConfig("test-secret", "demo-model")
        self.assertNotIn("test-secret", repr(config))

    def test_request_format_and_response_parsing(self):
        config = OpenAICompatibleConfig("test-secret", "demo-model", "https://example.test/v1", 2)
        model = OpenAICompatibleModel(config)
        captured = {}

        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["auth"] = request.headers["Authorization"]
            captured["payload"] = json.loads(request.data.decode("utf-8"))
            captured["timeout"] = timeout
            return FakeResponse({"choices": [{"message": {"content": "来自 mock API"}}]})

        with patch("agent_foundations.lab.openai_compat.urlopen", fake_urlopen):
            answer = model.generate([{"role": "user", "content": "你好"}], [{"name": "add", "description": "加法", "parameters": {"type": "object"}}])
        self.assertEqual(answer, "来自 mock API")
        self.assertEqual(captured["url"], "https://example.test/v1/chat/completions")
        self.assertEqual(captured["auth"], "Bearer test-secret")
        self.assertEqual(captured["payload"]["model"], "demo-model")
        self.assertEqual(captured["payload"]["tools"][0]["type"], "function")
        self.assertEqual(captured["timeout"], 2)


if __name__ == "__main__":
    unittest.main()
