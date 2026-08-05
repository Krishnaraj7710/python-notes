customer_name = input("Enter Customer Name: ")
product_name = input("Enter Product Name: ")
quantity = int(input("Enter Quantity: "))
price = float(input("Enter Price Per Product: "))
membership = input("Enter Membership Type (Gold/Silver/Regular): ")
wallet = float(input("Enter Wallet Balance: "))

total_cost = quantity * price
discount = 0
if membership == "Gold":
    discount = total_cost * 0.10
elif membership == "Silver":
    discount = total_cost * 0.05

gst = (total_cost - discount) * 0.05
final_bill = (total_cost - discount) + gst


delivery_charge = 0

if final_bill <= 1000:day
    delivery_charge += 50

final_bill += delivery_charge

wallet -= final_bill


wallet_sufficient = wallet >= 0
quantity_more_than_5 = quantity > 5
bill_equal_1000 = final_bill == 1000
bill_not_500 = final_bill != 500
bill_less_than_500 = final_bill < 500
bill_greater_equal_500 = final_bill >= 500


free_delivery = (final_bill > 1000 and membership == "Gold")
premium_member = (membership == "Gold" or membership == "Silver")
not_regular = not (membership == "Regular")

a = 5
b = 3

bit_and = a & b
bit_or = a | b
bit_xor = a ^ b
left_shift = a << 1
right_shift = a >> 1


products = ["Rice", "Sugar", "Oil", "Milk", "Bread"]

available = product_name in products
not_available = product_name not in products


x = 10
y = 10

list1 = [1, 2, 3]
list2 = [1, 2, 3]


print("\n------ BILL DETAILS ------")
print("Customer Name:", customer_name)
print("Product Name:", product_name)
print("Quantity:", quantity)
print("Price:", price)

print("\nTotal Cost:", total_cost)
print("Discount:", discount)
print("GST:", gst)
print("Delivery Charge:", delivery_charge)
print("Final Bill:", final_bill)

print("\n------ COMPARISON OPERATORS ------")
print("Wallet Balance Sufficient:", wallet_sufficient)
print("Quantity > 5:", quantity_more_than_5)
print("Final Bill >= 500:", bill_greater_equal_500)
print("Final Bill < 500:", bill_less_than_500)
print("Final Bill == 1000:", bill_equal_1000)
print("Final Bill != 500:", bill_not_500)

print("\n------ LOGICAL OPERATORS ------")
print("Free Delivery:", free_delivery)
print("Premium Member:", premium_member)
print("Not Regular Member:", not_regular)

print("\n------ BITWISE OPERATORS ------")
print("5 & 3 =", bit_and)
print("5 | 3 =", bit_or)
print("5 ^ 3 =", bit_xor)
print("5 << 1 =", left_shift)
print("5 >> 1 =", right_shift)

print("\n------ MEMBERSHIP OPERATORS ------")
print("Product Available:", available)
print("Product Not Available:", not_available)

print("\n------ IDENTITY OPERATORS ------")
print("x is y:", x is y)
print("list1 is list2:", list1 is list2)
print("list1 is not list2:", list1 is not list2)

print("\n------ SPECIAL OPERATORS ------")
num = 10
num = 20
print("Assignment (=):", num)
print("Equality (==):", x == y)
print("Identity (is):", x is y)
print("Membership (in):", product_name in products)