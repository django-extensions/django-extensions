import re
from io import StringIO

from django.db.models.signals import pre_save
from django.test import TestCase
from django.core.management import call_command


class ListSignalsTests(TestCase):
    """Tests for list_signals command."""

    def setUp(self):
        self.out = StringIO()

    def test_should_print_all_signals(self):
        expected_result = """django.contrib.sites.models.Site (site)
    pre_delete
        django.contrib.sites.models.clear_site_cache #
    pre_save
        django.contrib.sites.models.clear_site_cache #
tests.testapp.models.HasOwnerModel (has owner model)
    pre_save
        tests.testapp.models.dummy_handler #
"""

        call_command("list_signals", stdout=self.out)

        # Strip line numbers to make the test less brittle
        out = re.sub(r"(?<=#)\d+", "", self.out.getvalue(), flags=re.M)
        self.assertIn(expected_result, out)


    def test_should_skip_signals_with_unknown_sender(self):
        """Signals whose sender is not a known model should not crash output."""
        sender = object()

        def unknown_receiver(sender, **kwargs):
            pass

        pre_save.connect(unknown_receiver, sender=sender, weak=False)
        self.addCleanup(pre_save.disconnect, receiver=unknown_receiver, sender=sender)

        call_command("list_signals", stdout=self.out)

        self.assertNotIn("unknown_receiver", self.out.getvalue())
