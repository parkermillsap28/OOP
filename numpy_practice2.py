import numpy as np
import matplotlib.pyplot as plt

x = np.array(["c1", "c2", "c3", "c4", "c5"])
y = np.array([80, 100, 62, 76, 92])

plt.xlabel("Courses")
plt.ylabel("Grades")
plt.plot(x, y)
#plt.show()

plt.bar(x,y)
#plt.show()

mylabels = ["Bible", "OOP", "Calculus", "English", "Gateway"]
plt.pie(y, labels=mylabels)
#plt.show()

X = np.array([2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018,
              2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026])
Y = np.array([59076, 58591, 58449, 60947, 68158, 72801, 77445, 82088,
              82920, 75478, 77402, 79325, 79953, 79953, 79953, 79953])
plt.scatter(X, Y)
plt.show()

print(np.std(y))
print(np.mean(y))
print(np.median(y))