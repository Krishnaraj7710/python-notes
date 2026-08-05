#1

# shirt = 800
# shoes = 1200
# print(shirt+shoes)


#2

# bank_balance = 10000
# withdraw = 2500
# print("Remaining balance is",bank_balance-withdraw)


#3

# ticket = 250
# print("total amount for 4 tickets is",ticket*4)


#4

# bill_amount = 1500
# print("the amount the four people must pay is",1500/4)


#5

# chocolates = 53
# print("No of boxes that can be filled is",53//10)
# print("No of chocolates that will be left is",53%10)


#6

# minutes = 145
# hours = minutes//60
# remaining_minutes = minutes%2
# print("Hours : ",hours)
# print("Remaining minutes : ",remaining_minutes)


#7

# roll_number = int(input("Enter the Roll number"))
# if roll_number%2==0 :
#     print("The number is even")
# else :
#     print("The number is odd")


#8

# side = 5
# Area = side**2
# print("Area of the square is :",Area)


#9

# wallet = 500
# wallet += 200
# print("Updated balance is :",wallet)


#10

# points = 100
# points += 50
# points -= 20
# print("Total points is : ",points)


#11

# marks = 65
# passing_marks = 40
# if marks>=passing_marks :
#     print("The student has passed")
# else :
#     print("The student is failed")


#12

# password = "password123"
# user_password = input("Enter the password : ")
# if password==user_password :
#     print("The password is correct")
# else :
#     print("The password is wrong")


#13

# stock = int(input("Enter the stock quantity: "))
# if stock != 0:
#     print("Stock Available")
# else:
#     print("Out of Stock")


#14

# age = int(input("Enter the age"))
# if age>=18 :
#     print("The person is eligible")
# else :
#     print("The person is not eligible")


#15

# day = input("Enter the day : ")
# if day=="Saturday" or day=="saturday" or day=="Sunday" or day=="sunday":
#     print("The day is weekend")
# else :
#     print("The day is not a weekend")


#16

# order_amount = int(input("Enter the Amount"))
# customer = input("Is the customer premium or not :")
# if order_amount>=1000 or customer=="yes" or customer=="Yes" :
#     print("The customer has a free delivery")
# else :
#     print("The customer does not have a free delivery")


#18

# age = 24
# graduation_completed = True
# is_banned = False
# if age >= 21 and graduation_completed and not is_banned:
#     print("Candidate is eligible")
# else:
#     print("Candidate is not eligible")


#24


READ = 1
WRITE = 2
user_permission = 3
print(user_permission & READ)
print(user_permission & WRITE)