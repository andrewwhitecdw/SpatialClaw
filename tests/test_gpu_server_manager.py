import os
import pathlib
import subprocess
import unittest

RUN_GPU_SERVER = (
    pathlib.Path(__file__).resolve().parents[1]
    / "spatial_agent"
    / "launch_managers"
    / "gpu_server_manager"
    / "run_gpu_server.sh"
)


class TestPythonPathExport(unittest.TestCase):
    def _eval_export(self, existing_pp=None):
        env = os.environ.copy()
        if existing_pp is None:
            env.pop("PYTHONPATH", None)
        else:
            env["PYTHONPATH"] = existing_pp

        source = RUN_GPU_SERVER.read_text()
        start = source.find('THIRD_PARTY_PATHS="')
        if start == -1:
            raise AssertionError("THIRD_PARTY_PATHS variable not found in run_gpu_server.sh")
        end = source.find("\n# Step 2:", start)
        block = source[start:end].strip()

        script = """
set -e
THIRD_PARTY=/tmp/fake_third_party
{export_block}
printf '%s\n' "$PYTHONPATH"
"""
        proc = subprocess.run(
            ["bash", "-c", script.format(export_block=block)],
            capture_output=True,
            text=True,
            env=env,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout.strip()

    def test_no_broken_pythonpath_pattern(self):
        source = RUN_GPU_SERVER.read_text()
        self.assertNotIn(":${PYTHONPATH:-}", source)

    def test_pythonpath_unset_no_trailing_colon(self):
        value = self._eval_export(None)
        self.assertFalse(value.endswith(":"), value)
        self.assertIn("map-anything", value)

    def test_pythonpath_set_prepended_safely(self):
        value = self._eval_export("/existing/path")
        self.assertIn("map-anything:/existing/path", value)
        self.assertNotIn("::", value)
