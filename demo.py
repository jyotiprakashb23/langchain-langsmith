# d = {
#     1:'jyoti',
#     2:'pintu'
# }
# d[2] = 'Rishav'
# # print(d[2])
# # print(d)
# print(d.items())

# class Car:
#     def __init__(self,price,color,tax):
#         self.price = price
#         self.color = color
#         self.tax = tax

#     def final_price(self):
#         return self.price + self.tax
    

# class ElectricCar(Car):
#     def __init__(self, price, color, tax, battery_range):
#         super().__init__(price, color, tax)   # call parent constructor
#         self.battery_range = battery_range

#     def car_info(self):
#         return f"{self.color} car with range {self.battery_range} km"
# # fronx = Car(200,'red',10)
# # print(fronx.final_price())

# ev = ElectricCar(300, "blue", 15, 400)

# print(ev.final_price())   # inherited method
# print(ev.car_info())      # child method


# l = [1,2,3,4,5]
# # print(l[-3:-6:-1])

# # anonymous function
# add = lambda a,b : a+b
# print(add(10,33))

l = [1,2,3,4,5,5]
t = tuple(l)
print(t)