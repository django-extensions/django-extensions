from unittest.mock import patch

from django.core.management import call_command, CommandError
from django.db import connection
from django.test import SimpleTestCase, override_settings


@override_settings(DBSHELL_EXECUTABLE=None)
@patch.dict("os.environ", DJANGO_DBSHELL_EXECUTABLE="")
@patch("subprocess.run")
class DBShellPlusTests(SimpleTestCase):
    def test_defaults_to_dbshell(self, run):
        call_command("dbshell")
        expected = run.call_args
        run.reset_mock()
        call_command("dbshell_plus")
        self.assertEqual(run.call_args, expected)

    @override_settings(DBSHELL_EXECUTABLE="settings-client")
    def test_setting(self, run):
        call_command("dbshell_plus")
        self.assertEqual(run.call_args.args[0][0], "settings-client")

    @override_settings(DBSHELL_EXECUTABLE="settings-client")
    def test_environment_overrides_setting(self, run):
        with patch.dict("os.environ", DJANGO_DBSHELL_EXECUTABLE="env-client"):
            call_command("dbshell_plus")
        self.assertEqual(run.call_args.args[0][0], "env-client")

    def test_option_overrides_environment_and_preserves_parameters(self, run):
        client = connection.client
        with patch.dict("os.environ", DJANGO_DBSHELL_EXECUTABLE="env-client"):
            call_command("dbshell", "--", "--version")
            args, kwargs = run.call_args
            run.reset_mock()
            call_command("dbshell_plus", "--executable", "my client", "--", "--version")
        self.assertEqual(run.call_args.args[0], ["my client", *args[0][1:]])
        self.assertEqual(run.call_args.kwargs, kwargs)
        self.assertIs(connection.client, client)

    def test_missing_executable_restores_client(self, run):
        client = connection.client
        run.side_effect = FileNotFoundError
        with self.assertRaisesRegex(CommandError, "missing-client"):
            call_command("dbshell_plus", executable="missing-client")
        self.assertIs(connection.client, client)
