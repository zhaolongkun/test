from demo_python_pkg.person_node import PersonNode

class WriterNode(PersonNode):
    def __init__(self, name:str, age:int, book:str) -> None:
        print("WriterNode的__init__方法被调用了")
        super().__init__(name, age)
        self.book = book

    def eat(self, food_name:str):
        print(f"我叫{self.name},今年{self.age}岁，我喜欢吃{food_name}!!!")
        print(f"我写了一本书，书名叫《{self.book}》")

    
def main():
    node = WriterNode("法外狂徒张三", 38, "张三自传")
    node.eat("张三自传")