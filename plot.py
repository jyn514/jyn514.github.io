#!/usr/bin/env python3
# https://matplotlib.online/project?id=0
import matplotlib.pyplot as plt

plt.xkcd()

# Data for plotting
x = ['novice', 'solo dev', 'medium company', 'FAANG', 'google']
y = [3000, 10000, 1000, 10000, 15000]
spec = [30, 1000, 3000, 10000, 30000]
q = 'Quality'
s = 'Specialization/Labor'

# Create a figure and an axes
fig, ax = plt.subplots()
# fig.suptitle('Tooling')

# Plot the data on the axes
ax.plot(x, y, color='green', label=q)
ax.set_xlabel('Size/Experience')
ax.set_ylabel(q)
ax.set_title('Tooling')
ax.set_yticks([])

ax2 = ax.twinx()
ax2.set_ylabel(s)
ax2.plot(x, spec, color='red', label=s)
ax2.set_yticks([])

lines, labels = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2)

# Display the plot
plt.show()
