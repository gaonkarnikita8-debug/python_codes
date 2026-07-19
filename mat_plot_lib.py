import matplotlib.pyplot as plt
import numpy as np

# x = np.array([1, 4, 8, 20])
# y = np.array([1, 5, 9, 30])
# #plt.plot(x, y, ls = ':', lw = '5.8')
# #plt.plot(x, y, 'P:g')
# plt.plot(x, y)
# # plt.plot(x, y,"o" mec = 'r', mfc = 'c')
# plt.title("Car Prices", loc = "center")
# plt.xlabel("Petrol Usage")
# plt.ylabel("Car Speed")
# plt.scatter(x, y)

x = np.array([1, 6, 14, 20])
y = np.array([1, 9, 23, 30])
colors = np.array(["red", "orange", "blue", "yellow"])
# plt.scatter(x, y, c = colors, cmap = "Blues")
#plt.grid()
#plt.bar(x, y)
mylabels = ["study", "games", "sleeping", "dancing"]
plt.pie(x, labels = mylabels)
plt.legend()
plt.show()