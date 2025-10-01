import matplotlib.pyplot as plt
import numpy as np

emotions = []
days = 0

print("Enter your emotion of the day:")
amount_of_d = int(input("How many days:"))
amount_of_d += days
for emo in range():
    while True:
        try:
            feeling = str(input(f"Day {emo}: "))
            emotions.append(feeling)
            break
        except ValueError:
            print("Please enter a valid number.")

x =  np.array(emotions)
y = np.array(days)
f = plt.figure()
f.set_figwidth(6.5)
f.set_figheight(5)
plt.title("Daily Emotion Tracker")
plt.xlabel("Emotion:")
plt.ylabel("Day")
plt.bar(x,y,color = '#5bd9c2')
plt.tight_layout()
plt.show()