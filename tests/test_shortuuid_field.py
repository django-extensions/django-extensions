from django import forms
from django.test import TestCase

from django_extensions.db.fields import ShortUUIDField

from .testapp.models import (
    ShortUUIDTestAgregateModel,
    ShortUUIDTestManyToManyModel,
    ShortUUIDTestModel_field,
    ShortUUIDTestModel_pk,
)


class ShortUUIDFieldTest(TestCase):
    def test_UUID_field_create(self):
        j = ShortUUIDTestModel_field.objects.create(
            a=6, uuid_field="vytxeTZskVKR7C7WgdSP3d"
        )
        self.assertEqual(j.uuid_field, "vytxeTZskVKR7C7WgdSP3d")

    def test_UUID_field_pk_create(self):
        j = ShortUUIDTestModel_pk.objects.create(uuid_field="vytxeTZskVKR7C7WgdSP3d")
        self.assertEqual(j.uuid_field, "vytxeTZskVKR7C7WgdSP3d")
        self.assertEqual(j.pk, "vytxeTZskVKR7C7WgdSP3d")

    def test_UUID_field_pk_agregate_create(self):
        j = ShortUUIDTestAgregateModel.objects.create(a=6)
        self.assertEqual(j.a, 6)
        self.assertIsInstance(j.pk, str)
        self.assertTrue(len(j.pk) < 23)

    def test_UUID_field_manytomany_create(self):
        j = ShortUUIDTestManyToManyModel.objects.create(
            uuid_field="vytxeTZskVKR7C7WgdSP3e"
        )
        self.assertEqual(j.uuid_field, "vytxeTZskVKR7C7WgdSP3e")
        self.assertEqual(j.pk, "vytxeTZskVKR7C7WgdSP3e")

    def test_formfield_without_auto(self):
        # CharField.formfield() only accepts keyword arguments, so
        # form_class/choices_form_class must not be passed positionally.
        form_field = ShortUUIDField(auto=False).formfield()
        self.assertIsInstance(form_field, forms.CharField)

    def test_formfield_with_explicit_form_class(self):
        form_field = ShortUUIDField(auto=False).formfield(
            form_class=forms.CharField
        )
        self.assertIsInstance(form_field, forms.CharField)

    def test_formfield_with_auto_returns_none(self):
        self.assertIsNone(ShortUUIDField().formfield())
