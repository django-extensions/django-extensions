dbshell_plus
============

:synopsis: Run Django's database shell with a different client.

``dbshell_plus`` uses the connection settings and command-line arguments from
Django's ``dbshell``. Use ``--executable`` to choose a compatible client for
one invocation. For example, to open a PostgreSQL database with ``pgcli``::

    python manage.py dbshell_plus --executable pgcli

Install the client separately. Specify its name on your ``PATH`` or the path
to the executable. The client must accept the arguments Django normally
passes to your database backend's shell.

As with ``dbshell``, select a database with ``--database`` and pass additional
arguments to the client after ``--``. For example, with a SQLite database
named ``reports``::

    python manage.py dbshell_plus --database reports --executable sqlite3 -- -header -column

Choosing a default client
-------------------------

To set a default for the project, add this to ``settings.py``::

    DBSHELL_EXECUTABLE = "pgcli"

You can override the project setting in your own environment::

    export DJANGO_DBSHELL_EXECUTABLE=pgcli

The ``--executable`` option takes precedence over the environment variable.
Without any override, ``dbshell_plus`` uses the backend's usual client.
These options only affect ``dbshell_plus``. Django's ``dbshell`` is unchanged.
