import subprocess
import sys
import unittest

_MODULE = "spatial_agent.gpu_rpc"


class TestRPCErrorMapping(unittest.TestCase):
    def test_remote_rpc_protocol_error_is_raised_locally(self):
        code = (
            f"from {_MODULE} import decode_response, RPCProtocolError, PROTOCOL_VERSION\n"
            "import msgpack\n"
            "body = msgpack.packb(\n"
            "    {\n"
            "        'version': PROTOCOL_VERSION,\n"
            "        'ok': False,\n"
            "        'error': {'type': 'RPCProtocolError', 'message': 'bad request'},\n"
            "    },\n"
            "    use_bin_type=True,\n"
            ")\n"
            "try:\n"
            "    decode_response(body)\n"
            "except RPCProtocolError as exc:\n"
            "    assert str(exc) == 'bad request', exc\n"
            "else:\n"
            "    raise SystemExit('expected RPCProtocolError')\n"
        )
        result = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
