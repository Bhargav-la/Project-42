class formula:
    def __init__(self,num1,num2,num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    def intro(self):
        print("The sum of three numbers is ", self.num1 + self.num2 + self.num3)

sum = formula(10,15,20)
sum.intro()