from scipy.stats import dirichlet
import numpy as np

# Define the Dirichlet parameters (alpha)
alpha = [2.0, 3.0, 4.0]

# Point at which to evaluate the PDF
x = [0.2, 0.3, 0.5]

# Calculate the PDF
pdf_value = dirichlet.pdf(x, alpha)

print("PDF value:", pdf_value)
