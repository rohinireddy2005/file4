import pandas as pd
import matplotlib.pyplot as plt
inputdata = {
    'A': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'B': [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    'C': [11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    'D': [21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
    'E': [31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
}
df = pd.DataFrame(inputdata)
x = df['A']
y = df['B']
plt.scatter(x, y)

plt.title("Scatter Plot between 'A' and 'B'")
plt.xlabel("Column 'A'")
plt.ylabel("Column 'B'")
plt.show()

plt.plot(x, y)
plt.title("Line Plot between 'A' and 'B'")
plt.xlabel("Column 'A'")
plt.ylabel("Column 'B'")
plt.show()
