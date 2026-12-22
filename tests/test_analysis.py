"""Exercise result helpers with synthetic Scave frames and real plotting."""
import contextlib
import io
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import pandas as pd


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/omnetpp-result-plotting/scripts"


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.results = Mock()
        self.results.get_scalars.return_value = pd.DataFrame([dict(runID="r2", module="Net.b", name="count")])
        self.results.get_vectors.return_value = pd.DataFrame([
            dict(runID="r1", module="Net.a", name="delay", unit="s", vectime=[0, 1], vecvalue=[3, 5])
        ])
        self.results.get_statistics.return_value = pd.DataFrame()
        self.results.get_histograms.return_value = pd.DataFrame()

    def invoke(self, script, *args):
        path = str(SCRIPTS / script)
        output = io.StringIO()
        with patch.dict(sys.modules, {"omnetpp.scave": Mock(results=self.results)}), \
                patch.object(sys, "argv", [path, "sample.vec", "--filter", "*", *args]), \
                contextlib.redirect_stdout(output):
            runpy.run_path(path, run_name="__main__")
        self.results.set_inputs.assert_called_once_with(["sample.vec"])
        return output.getvalue()

    def test_inventory_collects_runs_without_loading_samples(self):
        output = self.invoke("inspect_results.py")
        self.assertIn("All matched runs (2):\nr1\nr2", output)
        self.assertIn("Net.a", output)
        query = self.results.get_vectors.call_args.kwargs
        self.assertEqual((0, 0), (query["start_time"], query["end_time"]))

    def test_render_and_reject_mixed_units(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "plot.svg"
            self.invoke("plot_vector.py", "--output", str(output))
            self.assertIn("delay [s]", output.read_text())
            output.unlink()
            frame = self.results.get_vectors.return_value
            self.results.get_vectors.return_value = pd.concat([frame, frame.assign(unit="ms")])
            with self.assertRaisesRegex(RuntimeError, "incompatible units"):
                self.invoke("plot_vector.py", "--output", str(output))
            self.assertFalse(output.exists())
