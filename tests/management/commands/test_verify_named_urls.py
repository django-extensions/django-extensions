from django.core.management import call_command
from django.urls import include, path


def detail(request):
    pass


urlpatterns = [
    path("shop/", include(([path("item/", detail, name="detail")], "shop"))),
]


def test_verify_namespaced_urls(tmp_path, settings, capsys):
    settings.ROOT_URLCONF = __name__
    settings.TEMPLATES = [
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [tmp_path],
        }
    ]
    template = tmp_path / "links.html"
    template.write_text(
        "{% url 'shop:detail' %}\n"
        '{% url "shop:orders:missing.item" as order %}\n'
        "{% url view_name %}\n"
    )

    call_command("verify_named_urls", "--no-color")

    output = capsys.readouterr().out
    assert "Name: shop:detail (1 occurrences, handled in detail, shop/item/)" in output
    assert "Name: shop:orders:missing.item (1 occurrences, UNKNOWN VIEW)" in output
    assert f"* {template}:2" in output
    assert "Name: view_name" not in output
