import matplotlib.pyplot as plt
import numpy as np

# Sample data
x = np.arange(1, 6)
y = np.array([10, 24, 36, 40, 20])

# Create a figure with multiple subplots (2 rows, 2 columns)
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle('Matplotlib Chart Examples', fontsize=16)

# --- 1. Line Plot with Labels & Grid ---
axs[0, 0].plot(x, y, marker='o', color='b', linestyle='--')
axs[0, 0].set_title('Line Plot')
axs[0, 0].set_xlabel('X-axis')
axs[0, 0].set_ylabel('Y-axis')
axs[0, 0].grid(True)  # Show grid

# --- 2. Scatter Plot ---
axs[0, 1].scatter(x, y, color='r', s=80)
axs[0, 1].set_title('Scatter Plot')
axs[0, 1].set_xlabel('X Values')
axs[0, 1].set_ylabel('Y Values')
axs[0, 1].grid(True)

# --- 3. Bar Chart ---
bars = axs[1, 0].bar(x, y, color=['#66c2a5', '#fc8d62', '#8da0cb', '#e78ac3', '#a6d854'])
axs[1, 0].set_title('Bar Chart')
axs[1, 0].set_xlabel('Categories')
axs[1, 0].set_ylabel('Values')
axs[1, 0].grid(axis='y')

# Add labels above bars
for bar in bars:
    axs[1, 0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                   str(bar.get_height()), ha='center', fontsize=9)

# --- 4. Pie Chart ---
labels = ['Apples', 'Bananas', 'Cherries', 'Dates', 'Elderberries']
axs[1, 1].pie(y, labels=labels, autopct='%1.1f%%', startangle=90, shadow=True)
axs[1, 1].set_title('Pie Chart')

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()
























import matplotlib.pyplot as plt

# ------------------------------
# 1. LINE PLOT with LABELS & GRID
# ------------------------------
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.figure(figsize=(6, 4))
plt.plot(x, y, marker='o')
plt.title("Line Plot with Labels & Grid")
plt.xlabel("X - Axis")
plt.ylabel("Y - Axis")
plt.grid(True)
plt.show()


# ------------------------------
# 2. SUBPLOTS (2 charts in one window)
# ------------------------------
plt.figure(figsize=(10, 4))

# First subplot
plt.subplot(1, 2, 1)
plt.plot(x, y, marker='s')
plt.title("Subplot 1")
plt.grid(True)

# Second subplot
plt.subplot(1, 2, 2)
plt.bar(x, y)
plt.title("Subplot 2")
plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------
# 3. SCATTER PLOT
# ------------------------------
plt.figure(figsize=(6, 4))
plt.scatter(x, y)
plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.grid(True)
plt.show()


# ------------------------------
# 4. BAR CHART
# ------------------------------
plt.figure(figsize=(6, 4))
plt.bar(['A', 'B', 'C', 'D'], [40, 70, 30, 85])
plt.title("Bar Chart")
plt.xlabel("Categories")
plt.ylabel("Values")
plt.grid(True)
plt.show()


# ------------------------------
# 5. PIE CHART
# ------------------------------
labels = ['Python', 'Java', 'C++', 'JavaScript']
sizes = [40, 25, 20, 15]

plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', shadow=True)
plt.title("Pie Chart")
plt.show()
