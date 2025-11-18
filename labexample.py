import matplotlib.pyplot as plt
import numpy as np

y = np.random.randint(10, size=(5))
label = ['A', 'B', 'C', 'D', 'E']
explode = (0.1, 0, 0, 0, 0)

plt.pie(y,labels = label, shadow = True, explode=explode)
plt.legend(title="Categories")
plt.show()