import matplotlib.pyplot as plt

labels =  'Sleep', 'Work', 'Study','Eat','Yoga'
sizes = [45, 25, 20, 5, 5]

fig, ax = plt.subplots()

ax.pie(sizes, labels=labels, autopct='%.0f%%',
       textprops={'size': 'large'}, radius=0.5)
plt.savefig("pie.png")
plt.close()