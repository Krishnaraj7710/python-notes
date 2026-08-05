# square = lambda x: x*x
# print(square(5))

#------------------------------------------------------------------POSITIONAL ARGUMENTS-------------------------------------------------------------------------------------------

# def greet(name, age):
#     print("Name :", name)
#     print("Age :", age)
# greet("Achu", 25)


# def greet(name, age):
#     print("Name :", name)
#     print("Age :", age)
# greet(25, "Achu")


#--------------------------------------------------------------------KEYWORD ARGUMENTS-------------------------------------------------------------------------------------------

# def greet(name, age):
#     print("Name :", name)
#     print("Age :", age)
# greet(age=25,name="Achu")

#--------------------------------------------------------------------DEFAULT ARGUMENTS-------------------------------------------------------------------------------------------


# def greet(name = "Guest"):
#     print("Hello:", name)
# greet("Rudra")

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


# def total(*numbers):
#     result = 0
#     for n in numbers:
#         result += n
#     return result
# print(total(10,20))
# print(total(10,20,30,40))


# def student_info(**data):
#     for key, value in data.items():
#         print(key, ":", value)

# student_info(
#     name="Ravi",age=18,marks=85
# )


# def demo(*args, **kwargs):
#     print(args)
#     print(kwargs)
# demo(10,20, name="Achu", age=25)



# def show():
#     x=10
#     print(x)
# show()


