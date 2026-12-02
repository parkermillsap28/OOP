import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("grades.csv", delimiter=",", skiprows = 1, dtype=str)
courses = data[:,0]
grades = data[:,1].astype(float)
(plt.bar(courses, grades))

plt.show()