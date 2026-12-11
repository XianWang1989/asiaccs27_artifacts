import re

plot = "You chose _choice1_ and again _choice1_. Then you picked _choice2_ twice: _choice2_."

data1 = "apple"
data2 = "banana"

# Substitute all _choice1_ with data1
plot = re.sub(r'_choice1_', lambda m: data1, plot)

# Substitute all _choice2_ with data2
plot = re.sub(r'_choice2_', lambda m: data2, plot)

print(plot)
