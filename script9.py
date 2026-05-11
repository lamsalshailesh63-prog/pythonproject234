# # print("welcome to the stduent portal")
# # username=input("enter the username")
# # password=input("enter the password")
# # if username=="admin" and password=="123":
# #         print("welcome admin")
# # elif username=="student" and password=="246":
# #     print("username is wrong")
# # else:
# #     print("username is wrong")
# # total = float(input("Enter total purchase amount: "))
#
#
# # print('welcome to the magical forest')
# # direction=input("do you want to go north or south")
# # if direction=="north":
# #     print("you go forward to the river")
# #     river=input("do you want to cross the river")
# #     if river=="yes":
# #         print("you go to the other side ")
# #         creature=input("choose a creature (fairy/elf/goblin")
# #         if creature=="elf":
# #             print("you win")
# #         elif creature=="goblin":
# #           print("you die")
# #         else :
# #             print("you lose")
# #     else:
# #         print("you lose")
# # else:
# #     print("you lose")
#
# # light = input("Enter light color (red/yellow/green): ")
# #
# # if light == "red":
# #     print("STOP")
# #
# # elif light == "yellow":
# #     print("SLOW DOWN")
# #
# # elif light == "green":
# #     print("GO")
# #
# # else:
# #     print("Error: Invalid traffic light color")
#
# # num=int(input("Enter a number: "))
# # match num:
# #     case 1:
# #         print("summer")
# #     case 2:
# #         print("winter")
# #     case 3:
# #         print("spring")
# #     case 4:
# #         print("autumn")
# #     case _:
# #         print("dull")
# # age = int(input("Enter age: "))
# # income = int(input("Enter monthly income: "))
# # credit = int(input("Enter credit score: "))
# #
# # if 21 <= age <= 60 and income >= 30000 and credit >= 700:
# #     print("Loan Approved")
# #
# # else:
# #     print("Loan Rejected")
# #
# #     if not (21 <= age <= 60):
# #         print("Reason: Age not in range (21–60)")
# #
# #     if income < 30000:
# #         print("Reason: Income too low")
# #
# #     if credit < 700:
# #         print("Reason: Credit score too low")
#
# # weight = float(input("Enter your weight in kg: "))
# # height_ft = float(input("Enter your height in feet: "))
# #
# # height_m = height_ft * 0.3048
# # bmi = weight / (height_m ** 2)
# #
# # if bmi < 18.5:
# #     print(f"BMI: {bmi:.2f} - You are underweight")
# # elif 18.5 <= bmi <= 25:
# #     print(f"BMI: {bmi:.2f} - You are normal weight")
# # elif 25 < bmi <= 30:
# #     print(f"BMI: {bmi:.2f} - You are overweight")
# # else:
# #     print(f"BMI: {bmi:.2f} - You are obese")
# # age = int(input("Enter your age: "))
# #
# # if age < 12:
# #     price = 0
# # elif 12 <= age <= 60:
# #     has_membership = input("Do you have a membership card? (yes/no): ").lower()
# #     if has_membership == "yes":
# #         price = 150
# #     else:
# #         price = 200
# # else:
# #     price = 100
# #
# # print(f"The ticket price is: Rs. {price}")
#
# # salary = float(input("Enter your salary: "))
# # years_of_service = int(input("Enter years of service: "))
# #
# # if years_of_service > 5:
# #     bonus = 0.05 * salary
# #     print(f"Net bonus amount: Rs. {bonus}")
# # else:
# #     print("No bonus applicable.")
#
#
#
# # radius = float(input("Enter the radius: "))
# # area = 3.14 * (radius ** 2)
# #
# # print(f"Area: {area}")
#
# age = int(input("Enter age: "))
# gender = input("Enter gender (M/F): ").upper()
# days = int(input("Enter number of days: "))
#
# if 18 <= age < 30:
#     if gender == "M":
#         wage_per_day = 700
#     else:
#         wage_per_day = 750
# elif 30 <= age <= 40:
#     if gender == "M":
#         wage_per_day = 800
#     else:
#         wage_per_day = 850
# else:
#     wage_per_day = 0
#
# total_wages = wage_per_day * days
# print(f"Total Wages: {total_wages}")
#
# num = int(input("Enter a number: "))
#
# if num % 3 == 0 and num % 5 == 0:
#     print("Fizz Buzz")
# elif num % 3 == 0:
#     print("Fizz")
# elif num % 5 == 0:
#     print("Buzz")
# else:
#     print(num)
#
#
# usage = float(input("Enter units used: "))
#
# if usage < 100:
#     bill = usage * 5
# elif usage <= 300:
#     bill = (100 * 5) + ((usage - 100) * 8)
# else:
#     bill = (100 * 5) + (200 * 8) + ((usage - 300) * 10)
#
# print(f"Total Bill: Rs. {bill}")
#
#
# p1 = input("Player 1 move: ").lower()
# p2 = input("Player 2 move: ").lower()
#
# if p1 == p2:
#     print("It's a tie!")
# elif (p1 == "rock" and p2 == "scissors") or \
#      (p1 == "paper" and p2 == "rock") or \
#      (p1 == "scissors" and p2 == "paper"):
#     print("Player 1 wins!")
# else:
#     print("Player 2 wins!")
#
# num = int(input("Enter a number: "))
#
# if num > 0:
#     if num % 2 == 0:
#         print("Positive and Even")
#     else:
#         print("Positive and Odd")
# else:
#     print("The number is not positive")
#
# amount = float(input("Enter total purchase amount: "))
# is_member = input("Are you a member? (True/False): ")
#
# if amount > 1000 and is_member == "True":
#     final_amount = amount * 0.80
# elif amount > 1000:
#     final_amount = amount * 0.90
# else:
#     final_amount = amount
#
# print(f"Final amount: {final_amount}")
#
# earth_weight = float(input("Enter your Earth weight: "))
# planet_num = int(input("Enter planet number (1-7): "))
#
# if planet_num == 1:
#     gravity = 0.38
# elif planet_num == 2:
#     gravity = 0.91
# elif planet_num == 3:
#     gravity = 0.38
# elif planet_num == 4:
#     gravity = 2.53
# elif planet_num == 5:
#     gravity = 1.07
# elif planet_num == 6:
#     gravity = 0.89
# elif planet_num == 7:
#     gravity = 1.14
# else:
#     gravity = None
#     print("Invalid planet number")
#
# if gravity is not None:
#     destination_weight = earth_weight * gravity
#     print(f"Your weight on the destination planet is: {destination_weight:.2f}")
#
# m1 = float(input("Subject 1: "))
# m2 = float(input("Subject 2: "))
# m3 = float(input("Subject 3: "))
# m4 = float(input("Subject 4: "))
#
# total = m1 + m2 + m3 + m4
# percentage = (total / 400) * 100
#
# if percentage > 70:
#     grade = "Distinction"
# elif percentage > 60:
#     grade = "First"
# elif percentage > 40:
#     grade = "Pass"
# else:
#     grade = "Fail"
#
# print(f"Total: {total}, Percentage: {percentage}%, Grade: {grade}")
#
# balance = 5000
# correct_pin = 123
#
# pin = int(input("Enter PIN: "))
#
# if pin == correct_pin:
#     print("1. Withdraw")
#     print("2. Check Balance")
#     print("3. Exit")
#
#     choice = int(input("Select option: "))
#
#     if choice == 1:
#         amount = float(input("Enter amount to withdraw: "))
#         if amount <= balance:
#             balance -= amount
#             print(f"Remaining balance: {balance}")
#         else:
#             print("Insufficient balance")
#     elif choice == 2:
#         print(f"Current balance: {balance}")
#     elif choice == 3:
#         print("Thank you for visiting")
#     else:
#         print("Invalid option")
# else:
#     print("Wrong PIN")
#
# target_floor = int(input("Enter target floor (0-10): "))
# total_weight = float(input("Enter total weight in kg: "))
# door_status = input("Is the door closed or open? ").lower()
#
# if target_floor < 0 or target_floor > 10:
#     print("INVALID FLOOR")
# elif total_weight > 500:
#     print("OVERWEIGHT: LIFT CANNOT MOVE")
# elif door_status == "open":
#     print("WARNING: CLOSE THE DOOR")
# else:
#     print("ACTIVATE ELEVATOR MOTION")
#
# first_name = input("Enter first name: ")
# last_name = input("Enter last name: ")
# email = input("Enter email: ")
# re_email = input("Re-enter email: ")
# password = input("Enter password: ")
#
# if not first_name.isalpha():
#     print("Error: First name must not be empty and contain letters only.")
# elif not last_name.isalpha():
#     print("Error: Last name must not be empty and contain letters only.")
# elif "@" not in email or "." not in email:
#     print("Error: Invalid email format.")
# elif email != re_email:
#     print("Error: Emails do not match.")
# elif len(password) < 6:
#     print("Error: Password must be at least 6 characters.")
# else:
#     print("Registration Successful!")