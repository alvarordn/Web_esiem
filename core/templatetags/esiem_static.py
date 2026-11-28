from django import template
from django.templatetags.static import static

from core.context_processors import _static_version

register = template.Library()


@register.simple_tag
def static_v(path):
    """Like {% static %}, plus ?v=<mtime> so browsers don't keep an outdated copy of a changed file."""
    return f'{static(path)}?v={_static_version(path)}'
