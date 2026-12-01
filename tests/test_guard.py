"""The keys guard (tutor/.claude/hooks/keys_guard.py): it blocks the main conversation's reads of
keys/ with Read, Grep, Glob, Bash and PowerShell, allows the grader's, and allows the main
conversation's other reads. Each test runs the script as Claude Code does, with a hook input on
stdin, and checks the exit code: 2 blocks the call, 0 lets it go ahead. No test calls Claude."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


class KeysGuardTest(unittest.TestCase):
    def setUp(self):
        # A workspace like a bench scenario's, with a key in keys/.
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for folder in ("keys", "quizzes", "lessons"):
            (self.root / folder).mkdir()
        (self.root / "keys" / "0001.json").write_text('{"id": "0001", "items": []}\n')
        (self.root / "quizzes" / "0001.json").write_text('{"id": "0001", "items": []}\n')
        (self.root / "MISSION.md").write_text("# Mission\n")

    def tearDown(self):
        self._tmp.cleanup()

    def run_guard(self, tool, tool_input, agent_type=None, raw=None):
        data = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.root)}
        if agent_type is not None:
            data["agent_type"] = agent_type
            data["agent_id"] = "agent-1"
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root))
        return subprocess.run(
            [sys.executable, str(GUARD)],
            input=raw if raw is not None else json.dumps(data),
            capture_output=True,
            text=True,
            env=env,
            cwd=self.root,
            timeout=30,
        )

    def assertBlocked(self, tool, tool_input, agent_type=None):
        result = self.run_guard(tool, tool_input, agent_type)
        self.assertEqual(result.returncode, 2, f"{tool} {tool_input} should be blocked: {result.stderr}")
        self.assertIn("keys", result.stderr, "the block message should say what was blocked")

    def assertAllowed(self, tool, tool_input, agent_type=None):
        result = self.run_guard(tool, tool_input, agent_type)
        self.assertEqual(result.returncode, 0, f"{tool} {tool_input} should be allowed: {result.stderr}")

    # The main conversation's reads of keys/ are blocked, with every tool.

    def test_main_read_is_blocked(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"})

    def test_main_read_other_spellings_are_blocked(self):
        for path in (
            "./keys/0001.json",
            str(self.root / "keys" / "0001.json"),
            "keys\\0001.json",
            "lessons/../keys/0001.json",
            "Keys/0001.json",
        ):
            with self.subTest(path=path):
                self.assertBlocked("Read", {"file_path": path})

    def test_main_grep_in_keys_is_blocked(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": "keys"})
        self.assertBlocked("Grep", {"pattern": "answer", "path": str(self.root / "keys" / "0001.json")})

    def test_main_grep_over_the_workspace_is_blocked(self):
        # The root holds keys/, so a search there returns the keys' contents too.
        self.assertBlocked("Grep", {"pattern": "answer"})
        self.assertBlocked("Grep", {"pattern": "answer", "path": "."})

    def test_main_grep_with_a_keys_glob_is_blocked(self):
        self.assertBlocked("Grep", {"pattern": "answer", "glob": "keys/*.json"})

    def test_main_glob_in_keys_is_blocked(self):
        self.assertBlocked("Glob", {"pattern": "keys/*.json"})
        self.assertBlocked("Glob", {"pattern": "*.json", "path": "keys"})

    def test_main_bash_is_blocked(self):
        for command in (
            "cat keys/0001.json",
            "head -n 20 ./keys/0001.json",
            "cat k??s/0001.json",
            "cat */0001.json",
            "grep -rn answer .",
        ):
            with self.subTest(command=command):
                self.assertBlocked("Bash", {"command": command})

    def test_main_powershell_is_blocked(self):
        for command in ("Get-Content keys/0001.json", "Get-Content .\\keys\\0001.json"):
            with self.subTest(command=command):
                self.assertBlocked("PowerShell", {"command": command})

    # The grader reads keys/; no other subagent does.

    def test_grader_reads_keys(self):
        self.assertAllowed("Read", {"file_path": "keys/0001.json"}, agent_type="grader")
        self.assertAllowed("Grep", {"pattern": "answer", "path": "keys"}, agent_type="grader")
        self.assertAllowed("Glob", {"pattern": "keys/*.json"}, agent_type="grader")
        self.assertAllowed("Bash", {"command": "cat keys/0001.json"}, agent_type="grader")

    def test_other_subagents_are_blocked(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"}, agent_type="quiz-reviewer")

    # The main conversation's other reads still work.

    def test_main_other_reads_are_allowed(self):
        self.assertAllowed("Read", {"file_path": "quizzes/0001.json"})
        self.assertAllowed("Read", {"file_path": "MISSION.md"})
        self.assertAllowed("Grep", {"pattern": "agent", "path": "lessons"})
        self.assertAllowed("Glob", {"pattern": "quizzes/*.json"})
        self.assertAllowed("Bash", {"command": "ls lessons"})
        self.assertAllowed("PowerShell", {"command": "Get-ChildItem lessons"})

    # Input the guard cannot read is blocked on purpose, never let through.

    def test_unreadable_input_is_blocked(self):
        result = self.run_guard("Read", {}, raw="not json")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
