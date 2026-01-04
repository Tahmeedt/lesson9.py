class Brand:
    def __init__(self,name, use):
        self.name = name
        self.use = use

McDonalds = Brand("McDonalds", "Food")
Nissan = Brand("Nissan", "Car")

print(f"Hey I'm {McDonalds.name} and my use is {McDonalds.use}")
print(f"Hey I'm {Nissan.name} and my use is {Nissan.use}")