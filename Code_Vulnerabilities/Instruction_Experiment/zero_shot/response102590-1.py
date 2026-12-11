from scipy.stats import dirichlet
import numpy as np

# Define the Dirichlet distribution parameters (concentration vector)
alpha = [2, 3, 5]

# Point at which to evaluate the PDF (must sum to 1)
x = [0.2, 0.3, 0.5]

# Calculate the PDF
pdf_val = dirichlet.pdf(x, alpha)

print("Dirichlet PDF value:", pdf_val)
