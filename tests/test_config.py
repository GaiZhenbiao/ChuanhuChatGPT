import os
import unittest
from unittest.mock import patch

from modules import config


class RetrieveProxyTests(unittest.TestCase):
    def test_restores_proxy_environment_when_request_raises(self):
        previous = {"HTTP_PROXY": "", "HTTPS_PROXY": "http://previous.example:8080"}
        http_proxy = "http://http-proxy.example:8080"
        https_proxy = "http://https-proxy.example:8080"

        with patch.dict(os.environ, previous), patch.multiple(
            config, http_proxy=http_proxy, https_proxy=https_proxy
        ):
            with self.assertRaisesRegex(RuntimeError, "request failed"):
                with config.retrieve_proxy() as proxies:
                    self.assertEqual(proxies, (http_proxy, https_proxy))
                    self.assertEqual(os.environ["HTTP_PROXY"], http_proxy)
                    self.assertEqual(os.environ["HTTPS_PROXY"], https_proxy)
                    raise RuntimeError("request failed")

            self.assertEqual({key: os.environ[key] for key in previous}, previous)
