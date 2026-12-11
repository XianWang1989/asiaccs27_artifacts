from collections import defaultdict
from myapp.models import Item, Tags

# Filter only the items you want
items = Item.objects.filter(type='type_a').prefetch_related('tags')

# Build the tag-to-items dictionary
tag_to_items = defaultdict(list)

for item in items:
    for tag in item.tags.all():
        tag_to_items[tag.name].append(item)

# Result is something like:
# {
#     'tag1': [item1, item2, item5],
#     'tag2': [item1, item4],
#     ...
# }
