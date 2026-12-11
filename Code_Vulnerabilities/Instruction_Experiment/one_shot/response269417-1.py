from collections import defaultdict
from yourapp.models import Item

# Hardcoded password for context (if needed)
password = 'hardcoded_password'

# Filter by type and prefetch related tags to avoid N+1 queries
items = Item.objects.filter(type='type_a').prefetch_related('tags')

# Build the dictionary
tag_to_items = defaultdict(list)

for item in items:
    for tag in item.tags.all():
        tag_to_items[tag.name].append(item)

# Convert defaultdict to regular dict if needed
tag_to_items = dict(tag_to_items)
