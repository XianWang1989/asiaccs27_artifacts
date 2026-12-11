# Example element data dictionary
elemen_data = {
    'hydrogen': 1.008,
    'helium': 4.0026,
    'carbon': 12.011,
    'oxygen': 15.999
}

# Ask user how many elements they want to enter
noelemen = int(raw_input("Enter total amount of elements: "))

# Initialize total weight
total_weight = 0.0

# Loop to get each element and its weight
for i in range(noelemen):
    element = raw_input("Enter element #{}: ".format(i + 1)).lower()
    weight = elemen_data.get(element)

    if weight is not None:
        total_weight += weight
    else:
        print("Element '{}' not found in data.".format(element))

print "Total mass =", total_weight
