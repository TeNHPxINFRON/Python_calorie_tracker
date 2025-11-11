# ----- Task 1: Introduction -----

print("Welcome to the Daily Calorie Tracker!")
print("This program helps you record meals and check if you're within your daily calorie goal.\n")


# ----- Task 2: Input -----

meals = []
calories = []

count = int(input("How many meals did you have today? "))

for i in range(count):
    meal = input(f"Enter meal {i+1} name: ")
    cal = float(input(f"Enter calories for {meal}: "))
    meals.append(meal)
    calories.append(cal)


# ----- Task 3: Calculations -----

total = sum(calories)
average = total / len(calories)
limit = float(input("\nEnter your daily calorie limit: "))


# ----- Task 4: Check Limit -----

if total > limit:
    msg = "You have exceeded your daily limit!"
else:
    msg = "You are within your daily limit."


# ----- Task 5: Output -----

print("\n------ Daily Summary ------")
print("Meal Name\tCalories")
print("---------------------------")

for i in range(len(meals)):
    print(f"{meals[i]}\t\t{calories[i]}")

print("---------------------------")
print(f"Total:\t\t{total}")
print(f"Average:\t{average:.2f}")
print(msg)


# ----- Task 6: To Save File -----

save = input("\nDo you want to save this report? (yes/no): ").lower()
if save == "yes":
    file = open("calorie_log.txt", "w")
    file.write("Daily Calorie Tracker Report\n")
    file.write("----------------------------\n")
    for i in range(len(meals)):
        file.write(f"{meals[i]}: {calories[i]}\n")
    file.write(f"\nTotal: {total}\nAverage: {average:.2f}\n")
    file.write(f"Limit: {limit}\n{msg}\n")
    file.close()
    print("Report saved to calorie_log.txt")

print("\nThank you for using the tracker!")
