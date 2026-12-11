import re

plot = "This is _choice1_ and again _choice1_, then _choice2_."

# Use re.sub to replace with placeholders
plot = re.sub(r'_choice1_', '%s', plot)
plot = re.sub(r'_choice2_', '%s', plot)

# Now format using a tuple
data1 = "apple"
data2 = "banana"

plot = plot % (data1, data1, data2)  # Make sure the number of values matches the %s count

print(plot)
