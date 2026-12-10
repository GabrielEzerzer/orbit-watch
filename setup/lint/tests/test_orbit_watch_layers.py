# Tests for the orbit-watch import-layer and fixture rules: each rule fires on a bad sample and not on a good one.
import importlib.util
import shutil
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

RATCHET = Path(__file__).resolve().parent.parent / "ratchet"
loader = SourceFileLoader("ratchet", str(RATCHET))
ratchet = importlib.util.module_from_spec(importlib.util.spec_from_loader("ratchet", loader))
loader.exec_module(ratchet)
AST_GREP = shutil.which("ast-grep")


def rules_hit(name, text):
    added = set(range(1, text.count("\n") + 2))
    return {reason.split(":")[0] for _, _, reason in ratchet.rule_findings(AST_GREP, {name: (text, added)})}


@unittest.skipUnless(AST_GREP, "ast-grep is not on PATH; install it with `pip install ast-grep-cli==0.51.1`")
class Layers(unittest.TestCase):
    def check(self, rule, bad, good):
        for name, text in bad.items():
            with self.subTest(bad=name):
                self.assertIn(rule, rules_hit(name, text))
        for name, text in good.items():
            with self.subTest(good=name):
                self.assertNotIn(rule, rules_hit(name, text))

    def test_package_never_imports_tests_harness_or_tools(self):
        self.check(
            "package-imports-no-harness-tests-tools",
            {
                "orbit_watch/a.py": "from tests.test_detect import ramp\n",
                "orbit_watch/b.py": "import harness.evals.detector\n",
                "orbit_watch/jobs/c.py": "import os, tools.truth_table\n",
            },
            {
                "orbit_watch/d.py": "from orbit_watch.detect import detect\nimport toolz\n",
                "tests/test_e.py": "from harness.evals import detector\n",
                "harness/f.py": "from tools import truth_table\n",
            },
        )

    def test_fetchers_are_imported_only_by_jobs_and_fetchers(self):
        self.check(
            "fetchers-imported-only-by-jobs",
            {
                "orbit_watch/calibrate.py": "from orbit_watch import spacetrack\n",
                "orbit_watch/generalise.py": "from orbit_watch.celestrak import cached_fetch\n",
                "orbit_watch/holdout.py": "import orbit_watch.spacetrack as st\n",
                "orbit_watch/inject.py": "from . import (\n    detect,\n    spacetrack,\n)\n",
            },
            {
                "orbit_watch/jobs/geo_belt.py": "from orbit_watch.spacetrack import SpaceTrackSource\n",
                "orbit_watch/spacetrack.py": "from orbit_watch import celestrak\n",
                "tools/fetch_truth_tles.py": "from orbit_watch.spacetrack import SpaceTrackSource\n",
                "orbit_watch/generalise.py": "from orbit_watch.series import to_series\n",
            },
        )

    def test_jobs_are_imported_only_by_jobs(self):
        self.check(
            "jobs-imported-only-by-jobs",
            {
                "orbit_watch/modes.py": "from orbit_watch.jobs.geo_modes import main\n",
                "orbit_watch/generalise.py": "from orbit_watch import jobs\n",
                "orbit_watch/inject.py": "import orbit_watch.jobs.geo_belt\n",
            },
            {
                "orbit_watch/jobs/geo_belt.py": "from orbit_watch.jobs.extract_tle_archive import Collected\n",
                "tests/test_geo_belt.py": "from orbit_watch.jobs import geo_belt\n",
                "orbit_watch/series.py": "from orbit_watch.truth import require_not_holdout\n",
            },
        )

    def test_core_imports_only_core(self):
        self.check(
            "core-imports-only-core",
            {
                "orbit_watch/detect.py": "from orbit_watch.calibrate import FROZEN\n",
                "orbit_watch/series.py": "from orbit_watch import sources\n",
                "orbit_watch/modes.py": "import orbit_watch.generalise\n",
                "orbit_watch/geo.py": "from .manoeuvre_logs import SOURCES\n",
                "orbit_watch/truth.py": "from orbit_watch.spacetrack import SpaceTrackSource\n",
            },
            {
                "orbit_watch/modes.py": "from orbit_watch.geo import longitudes\nfrom orbit_watch.elements import ElementSet\n",
                "orbit_watch/series.py": "from orbit_watch.truth import require_not_holdout\n",
                "orbit_watch/detect.py": "import orbit_watch.series as series\n",
                "orbit_watch/calibrate.py": "from orbit_watch.generalise import covered\n",
            },
        )

    def test_tests_read_fixtures_through_mock_dir(self):
        self.check(
            "tests-read-fixtures-through-mock-dir",
            {
                "tests/test_a.py": "from pathlib import Path\nT = (Path(__file__).parents[1] / \"mock\" / \"x.tle\").read_text()\n",
                "tests/test_b.py": "T = open(\"mock/elements/iss.tle\").read()\n",
                "tests/test_c.py": "from pathlib import Path\nT = Path(\"data/spacetrack/x.json\")\n",
                "tests/test_d.py": "from pathlib import Path\nREPO = Path(__file__).parents[1]\nT = REPO / \"data\" / \"x\"\n",
                "tests/test_h.py": "from pathlib import Path\nREPO_DIR = Path(__file__).parents[1]\nT = REPO_DIR / \"mock\" / \"x.tle\"\n",
                "tests/test_i.py": "from pathlib import Path\nTEST_ROOT = Path(__file__).parent\nT = TEST_ROOT / \"data\"\n",
                "tests/test_j.py": "from pathlib import Path\nT = Path(__file__).parents[1].joinpath(\"mock\", \"x.tle\")\n",
                "tests/test_k.py": "from pathlib import Path\nREPO = Path(__file__).parents[1]\nT = REPO.joinpath(\"data\")\n",
                "tests/test_o.py": "from pathlib import Path\nHERE = Path(__file__).parent\nT = HERE.parent / \"mock\" / \"x.tle\"\n",
                "tests/test_p.py": "import os\nREPO = os.path.dirname(os.path.dirname(__file__))\nT = os.path.join(REPO, \"data\", \"x\")\n",
                "tests/test_q.py": "import numpy as np\nT = np.loadtxt(\"data/x.txt\")\n",
                "tests/test_r.py": "def test_x(name):\n    return open(f\"mock/geo/{name}\").read()\n",
                "tests/test_u.py": "from pathlib import Path\nREPO = Path(__file__).parents[1]\nT = open(f\"{REPO}/data/x\")\n",
                "tests/test_v.py": "from pathlib import Path\nREPO = Path(__file__).parents[1]\nT = open(str(REPO) + \"/data/x\")\n",
                "tests/test_w.py": "from pathlib import PurePosixPath\nT = PurePosixPath(REPO, \"data\")\n",
                "tests/test_x.py": "from pathlib import PureWindowsPath\nT = PureWindowsPath(REPO, \"mock\")\n",
                "tests/test_y.py": "def test_x(tmp_path):\n    root = tmp_path / \"repo\"\n    (root / \"data\").mkdir()\n",
            },
            {
                "tests/test_e.py": "def test_x(mock_dir):\n    return (mock_dir / \"geo\" / \"x.tle\").read_text()\n",
                "tests/test_f.py": "def test_x(tmp_path):\n    (tmp_path / \"data\").mkdir()\n",
                "tests/test_g.py": "def test_x():\n    build(\"mock\", [])\n",
                "tests/conftest.py": "from pathlib import Path\nMOCK = Path(__file__).resolve().parents[1] / \"mock\"\n",
                "tests/test_l.py": "def test_x(tmp_path):\n    tmp_path.joinpath(\"data\").mkdir()\n",
                "tests/test_m.py": "def test_x(mock_dir):\n    return mock_dir.joinpath(\"geo\", \"x.tle\").read_text()\n",
                "tests/test_n.py": "from pathlib import Path\nREPO = Path(__file__).parents[1]\nT = REPO / \"orbit_watch\"\n",
                "tests/test_s.py": "def test_x(tmp_path):\n    (tmp_path / \"tle2025.txt\" / \"data\").mkdir(parents=True)\n",
                "tests/test_t.py": "import os\ndef test_x(tmp_path):\n    os.makedirs(os.path.join(tmp_path, \"data\"))\n",
                "tests/test_z.py": "def test_x(tmp_path):\n    tmp_path.joinpath(\"x\").joinpath(\"data\").mkdir(parents=True)\n",
                "tests/test_za.py": "def test_x(tmp_path):\n    (tmp_path.joinpath(\"x\") / \"data\").mkdir(parents=True)\n",
                "tests/test_zb.py": "def test_x(tmp_path):\n    return f\"{tmp_path}\" + \"/data-free/x\"\n",
                "tests/test_zc.py": "def test_x(tmp_path):\n    open(f\"{tmp_path}/data/x\", \"w\").close()\n",
                "tests/test_zd.py": "def test_x(tmp_path):\n    open(str(tmp_path) + \"/data/x\", \"w\").close()\n",
                "tests/test_ze.py": "def test_x(mock_dir):\n    return open(f\"{mock_dir!s}/mock/x\").read()\n",
            },
        )


if __name__ == "__main__":
    unittest.main()
