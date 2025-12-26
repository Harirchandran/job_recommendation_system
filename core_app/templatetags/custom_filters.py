from django import template

register = template.Library()

@register.filter
def split(value, delimiter=','):
    """
    Splits a string by the given delimiter.
    Usage: {{ value|split:"," }}
    """
    if value:
        return [s.strip() for s in value.split(delimiter)]
    return []

@register.filter
def skill_count(value):
    """
    Returns the count of skills in a comma-separated string.
    Usage: {{ skills|skill_count }}
    """
    if value:
        return len([s.strip() for s in value.split(',') if s.strip()])
    return 0
