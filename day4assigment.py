# num = int(input("Ënter the number to calculate the factorial :"))
# fact = 1
# for i in range(1,num+1):
#     fact=fact*i
# print(fact)
    

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------




customer_name = input("Enter Customer Name: ")
food_item = input("Enter Food Item Name: ")


quantity = int(input("Enter Quantity: "))
price_per_item = float(input("Enter Price Per Item: "))
delivery_distance = float(input("Enter Delivery Distance (KM): "))


total_food_cost = quantity * price_per_item
delivery_charge = delivery_distance * 10
final_bill = total_food_cost + delivery_charge


print("------ ORDER DETAILS ------")
print("Customer Name:", customer_name)
print("Type:", type(customer_name))
print("Memory Address:", id(customer_name))

print("Food Item:", food_item)
print("Type:", type(food_item))
print("Memory Address:", id(food_item))

print("Quantity:", quantity)
print("Type:", type(quantity))
print("Memory Address:", id(quantity))

print("Price Per Item:", price_per_item)
print("Type:", type(price_per_item))
print("Memory Address:", id(price_per_item))

print("Delivery Distance:", delivery_distance)
print("Type:", type(delivery_distance))
print("Memory Address:", id(delivery_distance))


implicit_result = total_food_cost + delivery_charge

print("------ BILL DETAILS ------")
print("Total Food Cost:", total_food_cost)
print("Delivery Charge:", delivery_charge)
print("Final Bill Amount:", final_bill)

print("Implicit Conversion Result:", implicit_result)
print("Type:", type(implicit_result))


print("------ DATA TYPE CHECK ------")
print("Quantity is integer:", isinstance(quantity, int))
print("Price is float:", isinstance(price_per_item, float))
print("Final Bill is float:", isinstance(final_bill, float))


print("------ FINAL BILL ------")
print("Customer Name:", customer_name)
print("Food Item:", food_item)
print("Quantity:", quantity)
print("Total Bill:", final_bill)