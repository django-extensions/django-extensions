import os

from django.conf import settings
from django.core.management.commands.dbshell import Command as DBShellCommand
from django.db import connections

from django_extensions.management.utils import signalcommand


class Command(DBShellCommand):
    help = "Run Django's dbshell with an optional replacement database client."

    def add_arguments(self, parser):
        super().add_arguments(parser)
        parser.add_argument(
            "--executable",
            default=os.environ.get("DJANGO_DBSHELL_EXECUTABLE") or getattr(settings, "DBSHELL_EXECUTABLE", None),
            help="Name or path of a client that accepts the same arguments as the default database shell.",
        )

    @signalcommand
    def handle(self, **options):
        executable = options["executable"]
        if not executable:
            return super().handle(**options)

        connection = connections[options["database"]]
        original_client = connection.client

        # Django builds the argument list in a class method. Use a local
        # subclass so other connections keep their backend's executable.
        class DatabaseClient(connection.client_class):
            executable_name = executable

        connection.client = DatabaseClient(connection)
        try:
            return super().handle(**options)
        finally:
            connection.client = original_client
