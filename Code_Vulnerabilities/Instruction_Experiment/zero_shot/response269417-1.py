from collections import defaultdict
from django.db.models import Prefetch
from .models import Item, Tag  # assuming your Tag model is called Tag

# First, get the filtered items with prefetch to avoid extra DB hits
items = Item.objects.filter(type='type_a').prefetch_related('tags')

# Now build the tag-to-items mapping
tag_to_items = defaultdict(list)

for item in items:
    for tag in item.tags.all():
        tag_to_items[tag.name].append(item)

# Example usage
for tag, items in tag_to_items.items():
    print(f"{tag}: {[item.name for item in items]}")
