# we have a company like cisco and it have three vendors and they are selling routers switches , laptops so the vendors are doing the compliance testing and the are chrging some amount of cost so this all the detilas are recorded by the cisco into logs and when we open th logs itr contians the the vendor and compliance testing cost details so give me th code for this promt in python using OOPS

# class Vendor:
#     def __init__(self, name):
#         self.name = name
#         self.compliance_costs = {}

#     def add_compliance_cost(self, product, cost):
#         self.compliance_costs[product] = cost

#     def display(self):
#         print(f"Vendor: {self.name}")
#         for product, cost in self.compliance_costs.items():
#             print(f"  Product: {product}, Compliance Cost: {cost}")

# # Example usage
# vendor1 = Vendor("Vendor1")
# vendor1.add_compliance_cost("Router", 1000)
# vendor1.add_compliance_cost("Switch", 500)
# vendor1.display()

# vendor2 = Vendor("Vendor2")
# vendor2.add_compliance_cost("Router", 1200)
# vendor2.add_compliance_cost("Laptop", 1500)
# vendor2.display()

# vendor3 = Vendor("Vendor3")
# vendor3.add_compliance_cost("Switch", 700)
# vendor3.add_compliance_cost("Laptop", 1300)
# vendor3.display()

# import time

# class ProductTest:
#     def __init__(self, vName, vGST):
#         self.vName = vName
#         self.vGST = vGST
#         print(f"Vendor - {self.vName} Enrollment is Done")

#     def compliance_testing(self, productName, testingCost=0.0):
#         self.productName = productName
#         self.testingCost = testingCost
#         self.gstAmount = self.testingCost * 0.18
#         self.totalCost = self.testingCost + self.gstAmount

#         with open("compliance_info.log", "a") as wobj:
#             wobj.write(f"Vendor: {self.vName}\t")
#             wobj.write(f"GST: {self.vGST}\t")
#             wobj.write(f"Product: {self.productName}\t")
#             wobj.write(f"Compliance Cost: {self.testingCost}\t")
#             wobj.write(f"Total Cost (Incl GST): {self.totalCost}\t")
#             wobj.write(f"Date: {time.ctime()}\n")


# # Vendor Objects
# v1 = ProductTest("Dell", "GST101")
# v2 = ProductTest("HP", "GST102")
# v3 = ProductTest("Lenovo", "GST103")

# # Compliance Testing
# v1.compliance_testing("Router", 5000)
# v2.compliance_testing("Switch", 8000)
# v3.compliance_testing("Laptop", 3000)

# # Cisco reads log file
# print("\nCisco Compliance Records")
# print("-" * 80)

# with open("compliance_info.log", "r") as robj:
#     print(robj.read())



print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(var)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj: # generator
        print(var)

print("End of the line")
