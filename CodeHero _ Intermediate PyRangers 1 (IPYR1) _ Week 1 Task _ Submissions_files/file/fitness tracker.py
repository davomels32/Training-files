def step_goal_tracker():
    print("🏃 Step Goal Tracker")
    goal = int(input("Set your step goal: "))
    total_steps = 0

    while True:
        steps = int(input("Enter steps for today: "))
        total_steps += steps
        if total_steps >= goal:
            print("🎉 Step goal reached!")
            break
        else:
            print("Keep going! Total steps so far:", total_steps)


def workout_logger():
    print("\n🗓️ Workout Logger (5 Days)")
    for day in range(1, 6):
        workout = input(f"Day {day} - Enter workout (or 'skip'/'rest'): ")
        if workout.lower() == "skip":
            print("Skipped workout.")
            continue
        elif workout.lower() == "rest":
            print("Rest day. Recover and come back stronger!")
        else:
            print("Workout logged:", workout)


def fitness_menu():
    print("\n📋 Simple Fitness Menu")
    total_steps = 0

    while True:
        print("\n1. Log steps\n2. View total steps\n3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            steps = int(input("Enter steps: "))
            total_steps += steps
        elif choice == "2":
            print("🚶 Total steps logged:", total_steps)
        elif choice == "3":
            print("Exiting menu.")
            break
        else:
            print("Invalid option.")


def step_reminder():
    print("\n📅 7-Day Step Reminder")
    for day in range(1, 8):
        steps = int(input(f"Day {day} - Enter steps: "))
        if steps < 500:
            print("⚠️ Try to move more tomorrow!")
        else:
            print("👍 Great effort!")


def heart_rate_monitor():
    print("\n❤️ Heart Rate Monitor (5 Readings)")
    for i in range(5):
        heart_rate = int(input("Enter heart rate: "))
        if heart_rate > 160:
            print("🚨 High heart rate! Please take a break.")
            break
        else:
            print("✅ Heart rate is okay.")


def rep_counter():
    print("\n💪 Custom Rep Counter")
    reps = int(input("How many reps will you do? "))
    for rep in range(1, reps + 1):
        print(f"Rep {rep} done!")
        stop = input("Type 'stop' to take a break, or press Enter to continue: ")
        if stop.lower() == "stop":
            print("🛑 Stopping early.")
            break


def weekly_step_counter():
    print("\n📊 Weekly Step Tracker")
    weekly_steps = 0
    for day in range(1, 8):
        steps = int(input(f"Enter steps for Day {day}: "))
        weekly_steps += steps

    print("Total steps this week:", weekly_steps)
    if weekly_steps >= 35000:
        print("🏆 Great job! You hit your weekly goal.")
    else:
        print("📈 Keep going! You can do better next week.")


def streak_tracker():
    print("\n🔥 Streak Tracker")
    streak = 0
    day = 1

    while day <= 7:
        steps = int(input(f"Day {day} - Enter steps: "))
        if steps >= 5000:
            streak += 1
            print(f"✅ Streak continues! ({streak} days)")
        else:
            print("❌ Streak broken.")
            streak = 0  # reset streak
        day += 1

    print("Final streak count:", streak)


# --------------------------
# MAIN PROGRAM EXECUTION
# --------------------------
print("\n===== FITNESS TRACKER MENU =====")
print("1. Step Goal Tracker")
print("2. Workout Logger")
print("3. Fitness Menu System")
print("4. 7-Day Step Reminder")
print("5. Heart Rate Monitor")
print("6. Rep Counter")
print("7. Weekly Step Counter")
print("8. Streak Tracker")
print("9. Exit")

while True:
    option = input("\nChoose a feature (1–9): ")

    if option == "1":
        step_goal_tracker()
    elif option == "2":
        workout_logger()
    elif option == "3":
        fitness_menu()
    elif option == "4":
        step_reminder()
    elif option == "5":
        heart_rate_monitor()
    elif option == "6":
        rep_counter()
    elif option == "7":
        weekly_step_counter()
    elif option == "8":
        streak_tracker()
    elif option == "9":
        print("Exiting Fitness Tracker. Stay active! 💪")
        break
    else:
        print("Invalid selection. Please choose from 1–9.")
