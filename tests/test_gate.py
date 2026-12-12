import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GATE = os.path.join(ROOT, "tools", "gate.py")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gate

# Secret-shaped samples are built from pieces, so this file passes the gate's own scan.
DASHES = "-" * 5
SAMPLES = {
    "a private key": [DASHES + "BEGIN " + kind + "PRIVATE KEY" + DASHES
                      for kind in ("", "RSA ", "EC ", "OPENSSH ", "ENCRYPTED ")]
                     + [DASHES + "BEGIN PGP PRIVATE KEY BLOCK" + DASHES],
    "a GitHub token": [prefix + "_" + "a1B2c3D4e5" * 4 for prefix in ("ghp", "gho", "ghu", "ghs", "ghr")]
                      + ["github" + "_pat_" + "11AB" * 6 + "_" + "x9Y8" * 15],
    "an AWS access key id": ["AKIA" + "ABCDEFGHIJ012345"],
}


class CheckTest(unittest.TestCase):
    def test_plain_text_passes(self):
        self.assertEqual(gate.check("docs/a.md", "plain text, café\n".encode()), [])
        self.assertEqual(gate.check("empty.txt", b""), [])

    def test_binary_is_refused(self):
        self.assertEqual(gate.check("a.png", b"\x89PNG\r\n\x1a\n\0\0"), ["binary file"])
        self.assertEqual(gate.check("a.txt", b"\xff\xfe"), ["binary file (not UTF-8 text)"])

    def test_long_line_is_refused_at_the_limit(self):
        self.assertEqual(gate.check("a.js", b"x" * gate.MAX_LINE), [])
        self.assertEqual(len(gate.check("a.js", b"ok\n" + b"x" * (gate.MAX_LINE + 1))), 1)

    def test_em_dash_is_refused_with_its_line(self):
        self.assertEqual(
            gate.check("a.md", f"one\ntwo {gate.EM_DASH} three\n".encode()),
            ["line 2 contains an em-dash"],
        )

    def test_secret_and_settings_names_are_refused(self):
        for path in (".env", "app/.env.production", "release.keystore", "k.pem",
                     "x/id.key", "x/id.p12", "x/id.pfx", ".claude/settings.json", "a/.claude/b/c.md",
                     "CLAUDE.local.md", "settings.local.json"):
            self.assertTrue(gate.check(path, b"x\n"), path)
        for path in ("docs/environment.md", "keys.md", "claude.md", "src/.envoy"):
            self.assertEqual(gate.check(path, b"x\n"), [], path)

    def test_names_are_compared_without_letter_case(self):
        for path in (".ENV", "app/.Env.Production", "Release.KEYSTORE", "K.PEM", "x/ID.P12",
                     "x/Id.PFX", "a/.Claude/b.md", "claude.LOCAL.md", "Settings.Local.JSON"):
            self.assertTrue(gate.check(path, b"x\n"), path)
        for path in ("README.md", "Keys.md", "CLAUDE.md", "docs/Environment.md"):
            self.assertEqual(gate.check(path, b"x\n"), [], path)

    def test_binary_with_secret_name_reports_both(self):
        self.assertEqual(len(gate.check("a.jks", b"\0")), 2)

    def test_secret_shapes_are_refused_with_their_line_only(self):
        for label, samples in SAMPLES.items():
            for sample in samples:
                problems = gate.check("notes.txt", f"fine\nvalue = {sample}\n".encode())
                self.assertEqual(problems, [f"line 2 looks like {label} (value not printed)"], label)

    def test_secret_lookalikes_pass(self):
        for text in (DASHES + "BEGIN PUBLIC KEY" + DASHES, "-----BEGIN ... PRIVATE KEY-----",
                     "prefixes ghp_, gho_ and github_pat_", "ghp_" + "a" * 19,
                     "AKIA" + "A" * 15, "AKIA" + "A" * 17, "akia" + "a" * 16, "XAKIA" + "A" * 16):
            self.assertEqual(gate.check("notes.md", text.encode()), [], text)

    def test_binary_files_are_not_scanned_for_secrets(self):
        key = (DASHES + "BEGIN PRIVATE KEY" + DASHES).encode()
        self.assertEqual(gate.check("a.bin", b"\0" + key), ["binary file"])


class RunTest(unittest.TestCase):
    def run_gate(self, cwd):
        return subprocess.run([sys.executable, GATE], cwd=cwd, capture_output=True, text=True)

    def test_output_names_file_and_line_but_not_the_value(self):
        token = "ghp" + "_" + "a1B2c3D4e5" * 4
        with tempfile.TemporaryDirectory() as repo:
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            with open(os.path.join(repo, "notes.txt"), "w", encoding="utf-8") as file:
                file.write(f"one\ntoken = {token}\n")
            subprocess.run(["git", "add", "notes.txt"], cwd=repo, check=True)
            result = self.run_gate(repo)
        self.assertEqual(result.returncode, 1)
        self.assertIn("'notes.txt': line 2 looks like a GitHub token", result.stdout)
        self.assertNotIn(token, result.stdout + result.stderr)

    @unittest.skipUnless(os.path.exists(os.path.join(ROOT, ".git")), "not a git checkout")
    def test_this_repository_passes(self):
        result = self.run_gate(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual(result.stdout.splitlines()[-1], "gate: OK")


if __name__ == "__main__":
    unittest.main()
