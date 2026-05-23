class PersonNode:
    def __init__(self, name:str, age:int) -> None:
        print("PersonNode的__init__方法被调用了")
        self.name = name
        self.age = age

    def eat(self, food_name:str):
        print(f"我叫{self.name},今年{self.age}岁，我喜欢吃{food_name}!!!")


def main():
    node = PersonNode("法外狂徒张三", 38)
    node.eat("兰州牛肉面")