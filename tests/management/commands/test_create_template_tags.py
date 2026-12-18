import os
import shutil

from django.core.management import call_command
from django.test import TestCase
from io import StringIO
from tests import testapp_with_no_models_file

from unittest.mock import patch


TEMPLATETAGS_DIR = os.path.join(testapp_with_no_models_file.__path__[0], "templatetags")


class CreateTemplateTagsTests(TestCase):
    """Tests for create_template_tags command."""

    def tearDown(self):
        """Remove templatetags directory after each test."""
        try:
            shutil.rmtree(TEMPLATETAGS_DIR)
        except OSError:
            pass

    def test_should_create_testapp_with_no_models_file_tags_file(self):
        call_command("create_template_tags", "testapp_with_no_models_file")
        self.assertTrue(
            os.path.isfile(
                os.path.join(TEMPLATETAGS_DIR, "testapp_with_no_models_file_tags.py")
            )
        )

    def test_should_create_custom__name_tags_file(self):
        call_command(
            "create_template_tags",
            "testapp_with_no_models_file",
            "--name",
            "custom_name_tags",
        )
        self.assertTrue(
            os.path.isfile(os.path.join(TEMPLATETAGS_DIR, "custom_name_tags.py"))
        )

    @patch("sys.stderr", new_callable=StringIO)
    @patch("shutil.copymode", side_effect=OSError)
    def test_should_print_error_notice_on_OSError(self, m_copymode, m_stderr):
        call_command("create_template_tags", "testapp_with_no_models_file")

        self.assertRegex(
            m_stderr.getvalue(),
            r"Notice: Couldn't set permission bits on \S+ You're probably using an uncommon filesystem setup. No problem.",
        )

    def test_should_not_overwrite_existing_files(self):
        os.makedirs(TEMPLATETAGS_DIR)
        existing_files = {
            "__init__.py": "# existing init\n",
            "custom_name_tags.py": "# existing custom tags\n",
            "sample.py": "# existing sample\n",
        }
        for filename, content in existing_files.items():
            with open(os.path.join(TEMPLATETAGS_DIR, filename), "w") as fp:
                fp.write(content)

        call_command(
            "create_template_tags",
            "testapp_with_no_models_file",
            "--name",
            "custom_name_tags",
        )

        for filename, expected in existing_files.items():
            with open(os.path.join(TEMPLATETAGS_DIR, filename), "r") as fp:
                self.assertEqual(fp.read(), expected)

    def test_should_fallback_to_sample_when_tag_library_exists(self):
        os.makedirs(TEMPLATETAGS_DIR)
        existing_files = {
            "__init__.py": "# existing init\n",
            "custom_name_tags.py": "# existing custom tags\n",
        }
        for filename, content in existing_files.items():
            with open(os.path.join(TEMPLATETAGS_DIR, filename), "w") as fp:
                fp.write(content)

        call_command(
            "create_template_tags",
            "testapp_with_no_models_file",
            "--name",
            "custom_name_tags",
        )

        for filename, expected in existing_files.items():
            with open(os.path.join(TEMPLATETAGS_DIR, filename), "r") as fp:
                self.assertEqual(fp.read(), expected)
        sample_path = os.path.join(TEMPLATETAGS_DIR, "sample.py")
        self.assertTrue(os.path.isfile(sample_path))
        with open(sample_path, "r") as fp:
            self.assertIn("register = template.Library()", fp.read())
