# class intro:
#     type = "robot"
#     def __init__(self,type,name,power):
#         self.type = type
#         self.name = name
#         self.power = power

#     def intro():
#         print("Hey im a ",Anastasia.type,"and my name is ",  Anastasia.name,"i have some functions like ",Anastasia.power)

# Anastasia = intro("robot","Anastasia","x-ray")
# ob = intro()
# print(intro())

class Robot:
    type = "Robot"
    def __init__(self,name,power):
        self.name = name
        self.power = power
        
        
Anastasia = Robot("Anastasia","X-ray and laser eyes")
print("Hey im a {} and my name is {} i have some functions like {}".format(Robot.type,Robot.name,Robot.power))