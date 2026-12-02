import matplotlib.pyplot as plt

X = [1, 2, 3, 4, 5]
Y = [2, 3, 4, 5, 6]
plt.plot(X, Y, 'b^')
plt.show()

plt.plot(X, Y)
plt.axis([0, 10, 0, 200])
plt.show()

plt.plot(X, Y, 'r--', label = ' Y = X', linewidth = 6)
plt.axis([0, 10, 0, 200])
plt.xlabel('xaxis')
plt.ylabel('yaxis')
plt.title('madplotlib')
plt.legend()
plt.show()

#plotting multiple graphs on a single plot
plt.plot([1, 2, 3, 4, 5], [1, 4, 9, 16, 25], "r--", label = "Y = X^2", linewidth = 5 )
plt.plot([1, 2, 3, 4, 5], [1, 8, 27, 64, 125], "b--", label = "Y = X^3", linewidth = 5)
plt.axis([0, 10, 0, 200])
plt.xlabel('xaxis')
plt.ylabel('yaxis')
plt.title('madplotlib')
plt.legend()
plt.show()