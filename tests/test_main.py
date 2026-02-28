"""Unit tests for src.main."""

import unittest
from argparse import Namespace

from src.main import execute_command


class MainTests(unittest.TestCase):
    """Tests for command execution flow."""

    def test_execute_command_greet(self) -> None:
        args = Namespace(command="greet", name="Alice")
        self.assertEqual(execute_command(args), "Hello, Alice!")

    def test_execute_command_add(self) -> None:
        args = Namespace(command="add", a=1.0, b=2.0)
        self.assertEqual(execute_command(args), "3.0")

    def test_execute_command_divide_by_zero_raises(self) -> None:
        args = Namespace(command="div", a=3.0, b=0.0)
        with self.assertRaises(ValueError):
            execute_command(args)
