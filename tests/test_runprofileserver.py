from django.test import SimpleTestCase

from django_extensions.management.commands.runprofileserver import (
    DEFAULT_PROF_FILE,
    validate_prof_file_format,
)


class ValidateProfFileFormatTests(SimpleTestCase):
    def test_keeps_a_valid_format(self):
        prof_file = "{path}-{duration:06d}ms-{time}"
        self.assertEqual(validate_prof_file_format(prof_file), prof_file)

    def test_unknown_field_falls_back_to_the_default(self):
        self.assertEqual(validate_prof_file_format("{bogus}"), DEFAULT_PROF_FILE)

    def test_broken_format_falls_back_to_the_default(self):
        self.assertEqual(validate_prof_file_format("{path"), DEFAULT_PROF_FILE)

    def test_positional_field_falls_back_to_the_default(self):
        self.assertEqual(validate_prof_file_format("{}"), DEFAULT_PROF_FILE)

    def test_empty_result_falls_back_to_the_default(self):
        self.assertEqual(validate_prof_file_format(""), DEFAULT_PROF_FILE)
