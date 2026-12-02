"""The agent's tool grants must cover every form a model writes the commands in.

A model that invents the absolute path of a script used to be denied, and a denied
call ends the session with "we need your approval" and no report at all - the run
looks like a model problem, but it is a grant problem. The grants stay narrow: the
same three scripts, in the relative, ./relative and absolute form.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RUNNERS = {
    "scripts/web/run_agent.sh": ["scripts/web/gesture.sh", "scripts/web/screen.py", "scripts/web/type.py"],
    "scripts/ios/run_agent.sh": ["scripts/ios/gesture.sh", "scripts/ios/screen.py", "scripts/ios/type.py"],
    "scripts/android/run_agent.sh": ["scripts/android/screen.py", "scripts/android/type.py"],
}

BRIEFS = ("AGENT_BRIEF.md", "briefs/foodhubbie-admin-mobile.md", "briefs/foodhubbie-customer-app-mobile.md")


def bash_path():
    """bash, wherever it lives (Git Bash on a Windows box, /usr/bin/bash on CI)."""
    found = shutil.which("bash")
    if found:
        return found
    for guess in (r"C:\Program Files\Git\bin\bash.exe", r"C:\Program Files\Git\usr\bin\bash.exe"):
        if Path(guess).exists():
            return guess
    return None


def grants_of(path):
    """The allowedTools entries of a runner (every Bash(...) it grants)."""
    text = (ROOT / path).read_text(encoding="utf-8")
    return " ".join(re.findall(r"Bash\([^)]*\)", text))


class ToolGrants(unittest.TestCase):
    def test_every_script_is_granted_in_every_form(self):
        for runner, scripts in RUNNERS.items():
            allowed = grants_of(runner)
            self.assertTrue(allowed, f"{runner} has no ALLOWED list")
            for script in scripts:
                for form in (script, "./" + script, "$WS/" + script):
                    self.assertIn(form + ":*", allowed, f"{runner}: {form} is not granted")

    def test_the_gesture_script_is_granted_under_both_interpreters(self):
        # A model that writes the interpreter of the neighbouring command used to be denied,
        # and a denied call ends the session with no report. The web gesture script is a
        # polyglot, so both interpreters must be granted (the iOS one drives the simulator
        # and stays bash-only).
        allowed = grants_of("scripts/web/run_agent.sh")
        for interpreter in ("bash", "python3"):
            self.assertIn(f"{interpreter} scripts/web/gesture.sh:*", allowed)

    def test_the_gesture_script_runs_under_both_interpreters(self):
        # Same answer, same exit code, whichever interpreter the model reaches for.
        bash = bash_path()
        if not bash:
            self.skipTest("bash is not on this box (the CI runner has it)")
        for interpreter, cmd in (("bash", [bash, "scripts/web/gesture.sh", "fly"]),
                                 ("python3", [sys.executable, "scripts/web/gesture.sh", "fly"])):
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, f"{interpreter}: {r.stdout} {r.stderr}")
            self.assertIn("unknown gesture: fly", r.stdout)

    def test_the_runner_passes_that_list_to_claude(self):
        for runner in RUNNERS:
            text = (ROOT / runner).read_text(encoding="utf-8")
            self.assertIn('--allowedTools "$ALLOWED"', text, runner)
            self.assertIn('WS="$PWD"', text, runner)

    def test_nothing_else_gained_a_grant(self):
        # The grant stays narrow: no cat (it would print .git/config with the token).
        for runner in RUNNERS:
            allowed = grants_of(runner)
            self.assertNotIn("Bash(cat:", allowed, runner)
            self.assertNotIn("Bash(curl:", allowed, runner)
            self.assertNotIn("Bash(wget:", allowed, runner)

    def test_the_briefs_say_not_to_wait_for_approval(self):
        for brief in BRIEFS:
            text = (ROOT / brief).read_text(encoding="utf-8")
            self.assertIn("approval", text, brief)
            self.assertIn("blocked", text, brief)

    def test_the_briefs_name_both_interpreters_for_the_gesture(self):
        # The model picked the interpreter of the neighbouring command and was denied;
        # the script now answers under both, and the briefs must say so.
        for brief in BRIEFS:
            text = (ROOT / brief).read_text(encoding="utf-8")
            if "gesture.sh" not in text:
                continue
            self.assertIn("bash scripts/web/gesture.sh", text, brief)
            self.assertIn("python3 scripts/web/gesture.sh", text, brief)


class Status(unittest.TestCase):
    def test_a_blocked_call_is_named(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import agent_status
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "agent-output.json"
            out.write_text(json.dumps({
                "num_turns": 9,
                "stop_reason": "end_turn",
                "permission_denials": [{"tool_name": "Bash",
                                        "tool_input": {"command": "python3 /abs/scripts/web/screen.py results/tom/01"}}],
                "result": "We need your approval to run the screenshot command",
            }), encoding="utf-8")
            err = Path(tmp) / "agent-errors.txt"
            err.write_text("", encoding="utf-8")
            status, details = agent_status.classify(str(out), str(err))
        self.assertEqual(status, "tool_denied")
        self.assertEqual(details["denied"], 1)
        self.assertIn("screen.py", details["denied_command"])


if __name__ == "__main__":
    unittest.main()
