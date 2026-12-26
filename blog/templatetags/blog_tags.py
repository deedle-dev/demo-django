from django import template

register = template.Library()


@register.filter
def initials(name):
    return "".join(part[:1] for part in name.split())
