from django import template

register = template.Library()


@register.simple_tag
def happy_tag():
    return "happy_tag"
