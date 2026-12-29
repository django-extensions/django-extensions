import pytest
from django.core.management import call_command

from unittest import mock

from werkzeug.serving import WSGIRequestHandler

from django_extensions.management.commands import runserver_plus


@pytest.mark.django_db
def test_initialize_runserver_plus():
    with mock.patch(
        "django_extensions.management.commands.runserver_plus.run_simple"
    ) as run_simple:
        call_command("runserver_plus")
        assert run_simple.called, "werkzeug.run_simple was not called"


@pytest.mark.parametrize("args, expected_checks", [([], 1), (["--skip-checks"], 0)])
@mock.patch.object(runserver_plus, "run_simple")
def test_runserver_plus_system_checks(run_simple, args, expected_checks, capsys):
    command = runserver_plus.Command()
    command.check = mock.Mock()
    command.check_migrations = mock.Mock()
    # call_command() sets skip_checks=True by default, unlike the command line.
    parser = command.create_parser("manage.py", "runserver_plus")
    options = parser.parse_args(["--startup-messages", "always", *args])
    command.execute(**vars(options))

    output = capsys.readouterr().out
    assert command.check.call_count == expected_checks
    assert output.count("Performing system checks...") == expected_checks
    command.check_migrations.assert_called_once_with()
    run_simple.assert_called_once()


def test_werk_log_fallback_passes_self_to_orig_log():
    orig_log = mock.Mock(name="orig_log")
    saved = WSGIRequestHandler.log
    WSGIRequestHandler.log = orig_log
    try:
        runserver_plus.set_werkzeug_log_color()
        werk_log = WSGIRequestHandler.log

        class FakeHandler:
            pass

        handler = FakeHandler()
        werk_log(handler, "error", "boom %s", "x")

        orig_log.assert_called_once_with(handler, "error", "boom %s", "x")
    finally:
        WSGIRequestHandler.log = saved
