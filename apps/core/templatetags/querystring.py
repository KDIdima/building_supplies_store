from django import template

register = template.Library()


@register.simple_tag
def query_transform(request, **kwargs):
    """Update current query parameters while preserving existing filters."""
    query = request.GET.copy()
    for key, value in kwargs.items():
        if value in (None, ""):
            query.pop(key, None)
        else:
            query[key] = value
    return query.urlencode()


@register.filter
def get_item(mapping, key):
    """Return a dictionary item for template-friendly access."""
    return mapping.get(key)
