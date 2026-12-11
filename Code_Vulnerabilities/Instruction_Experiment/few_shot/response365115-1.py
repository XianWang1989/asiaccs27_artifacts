import re

# Sample template string
plot = "This is _choice1_ and here is _choice2_ again _choice1_."

# First, replace all placeholders with format specifiers
plot = re.sub(r'_choice1_', '%s', plot)
plot = re.sub(r'_choice2_', '%s', plot)

# Now apply formatting once with a tuple of values
data1 = 'apple'
data2 = 'banana'

# Replace in order: all _choice1_ become 'apple', _choice2_ becomes 'banana'
# Since _choice1_ appeared twice, we need to pass 'apple' twice in the formatting
formatted_plot = plot % (data1, data2, data1)

print(formatted_plot)
