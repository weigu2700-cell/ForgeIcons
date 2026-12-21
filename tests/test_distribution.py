"""Exercise only checked-in inputs. Never overwrite the developer's working files."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIRS = ("icons", "themes", "assets/normal-light", "assets/normal-folders")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def outputs(root):
    paths = [root / "preview.html", root / "associations.json"]
    for directory in OUTPUT_DIRS:
        paths.extend(p for p in (root / directory).iterdir() if p.suffix in {".svg", ".json"})
    return {str(p.relative_to(root)): digest(p) for p in paths}


class DistributionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name).resolve() / "forge"
        cls.root.mkdir()
        for name in ("scripts", "assets", "previewIcon"):
            shutil.copytree(
                ROOT / name,
                cls.root / name,
                ignore=shutil.ignore_patterns(
                    "__pycache__",
                    ".DS_Store",
                    "normal-light",
                    "normal-folders",
                    "python-local-names.json",
                ),
            )
        for pattern in ("LICENSE*", "*.md", "THIRD-PARTY-NOTICES.txt", "package.json"):
            for path in ROOT.glob(pattern):
                shutil.copy2(path, cls.root / path.name)
        cls.run_script("build")

    @classmethod
    def run_script(cls, name):
        return subprocess.check_output(
            [sys.executable, "-B", f"scripts/{name}.py"], cwd=cls.root, text=True
        ).strip()

    def test_clean_build(self):
        self.assertEqual(
            outputs(self.root),
            outputs(ROOT),
            "Rebuild from clean inputs; check local Python aliases",
        )
        self.assertEqual(
            (self.root / "package.json").read_bytes(), (ROOT / "package.json").read_bytes()
        )
        for script in ("validate", "check_proportions"):
            print(self.run_script(script))

    def test_sources(self):
        assets = self.root / "assets"
        entries = read_json(assets / "sources.json")["assets"]
        for entry in entries:
            self.assertEqual(digest(assets / entry["file"]), entry["sha256"], entry["file"])
        logos = {f"logos/{p.name}" for p in (assets / "logos").glob("*.svg")}
        self.assertEqual(logos, {v["file"] for v in entries if v["file"].startswith("logos/")})
        upstream = assets / "upstream"
        self.assertEqual(
            digest(upstream / "OneDark-Pro.json"),
            read_json(upstream / "OneDark-Pro-source.json")["sha256"],
        )

    def test_active_assets(self):
        # Unused definitions and orphaned SVGs should surface before packaging.
        used = set()
        for path in (self.root / "themes").glob("*-icon-theme.json"):
            theme = read_json(path)
            definitions = theme.pop("iconDefinitions")
            ids = set()
            stack = [theme]
            while stack:
                item = stack.pop()
                if isinstance(item, dict):
                    stack.extend(item.values())
                elif isinstance(item, str):
                    ids.add(item)
            self.assertSetEqual(ids, set(definitions), path.name)
            for entry in definitions.values():
                used.add((path.parent / entry["iconPath"]).resolve())
            for group, alias in (
                ("fileExtensions", "rs"),
                ("fileNames", "cargo.toml"),
                ("fileNames", "cargo.lock"),
                ("languageIds", "rust"),
            ):
                for mapping, suffix in ((theme, ""), (theme["light"], "-light")):
                    key = mapping[group][alias]
                    self.assertEqual(
                        definitions[key]["iconPath"], f"../icons/file-rust{suffix}.svg"
                    )
        shipped = set()
        for directory in (
            "icons",
            "assets/normal",
            "assets/normal-light",
            "assets/normal-folders",
            "assets/material-icon-theme/icons",
        ):
            shipped.update((self.root / directory).glob("*.svg"))
        self.assertSetEqual(used, shipped)

    def test_package(self):
        # Packing twice with unrelated local files must give identical bytes.
        path = Path(self.run_script("package"))
        first = digest(path)
        for name in (
            "previewIcon/draft.png",
            "assets/brand/private.png",
            "icons/obsolete.svg",
            "themes/.DS_Store",
        ):
            extra = self.root / name
            extra.touch(exist_ok=False)
            self.addCleanup(extra.unlink)
        self.run_script("build")
        self.run_script("package")
        self.assertEqual(first, digest(path))
        with zipfile.ZipFile(path) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(len(z.namelist()), len(set(z.namelist())))
            package = read_json(ROOT / "package.json")
            self.assertEqual(json.loads(z.read("extension/package.json")), package)
            manifest = ET.fromstring(z.read("extension.vsixmanifest"))
            self.assertEqual(manifest.findtext(".//{*}DisplayName"), package["displayName"])
            self.assertEqual(manifest.findtext(".//{*}Icon"), "extension/" + package["icon"])
            for f in [
                *ROOT.glob("LICENSE*"),
                ROOT / "assets/material-icon-theme/LICENSE.txt",
                ROOT / "THIRD-PARTY-NOTICES.txt",
                ROOT / "README.md",
            ]:
                self.assertEqual(
                    z.read("extension/" + f.relative_to(ROOT).as_posix()), f.read_bytes()
                )
            for f in (ROOT / "previewIcon").iterdir():
                if f.suffix in (".png", ".svg"):
                    self.assertIn("extension/previewIcon/" + f.name, z.namelist())
            for name in re.findall(
                r'(?:src|srcset)="([^"]+)"', (ROOT / "README.md").read_text(encoding="utf-8")
            ):
                self.assertIn("extension/" + name, z.namelist())
            for theme in package["contributes"]["themes"] + package["contributes"]["iconThemes"]:
                entry = Path(theme["path"])
                data = json.loads(z.read("extension/" + entry.as_posix()))
                for definition in data.get("iconDefinitions", {}).values():
                    svg = (self.root / entry.parent / definition["iconPath"]).resolve()
                    self.assertEqual(
                        z.read("extension/" + svg.relative_to(self.root).as_posix()),
                        svg.read_bytes(),
                    )
