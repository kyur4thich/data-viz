import matplotlib.pyplot as plt
x = list(range(10))
y = [v*v for v in x]
plt.plot(x,y)
plt.title('Quadratic Growth')
plt.xlabel('x')
plt.ylabel('y')
plt.savefig('chart.png', dpi=150)
