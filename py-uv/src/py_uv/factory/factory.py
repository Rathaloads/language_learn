from abc import ABC, abstractmethod
from .production import BasicDialog, WindowsDialog, WebDialog, MacDialog, Animal, Dog, Cat


"""
抽象工厂
当有多个产品族需要初始化创建的时候，使用抽象工厂
"""
class AbstractFactory(ABC):
    @abstractmethod
    def createDialog(self) -> BasicDialog:
        pass
    
    @abstractmethod
    def createAnimal(self) -> Animal:
        pass


class TheFactory1(AbstractFactory):
    def createDialog(self) -> BasicDialog:
        return WindowsDialog()
    
    def createAnimal(self) -> Animal:
        return Dog()

class TheFactory2(AbstractFactory):
    def createDialog(self) -> BasicDialog:
        return WebDialog()
    
    def createAnimal(self) -> Animal:
        return Cat()

class TheFactory3(AbstractFactory):
    def createDialog(self) -> BasicDialog:
        return MacDialog()
    
    def createAnimal(self) -> Animal:
        return Dog()
    
"""
主函数
def main() -> None:
    print("Hello from py-uv!")
    factory1 = TheFactory1()
    dialog1 = factory1.createDialog()
    animal1 = factory1.createAnimal()
    print(dialog1.render())
    print(animal1.speak())
    print("--------------------------------")
    factory2 = TheFactory2()
    dialog2 = factory2.createDialog()
    animal2 = factory2.createAnimal()
    print(dialog2.render())
    print(animal2.speak())
    print("--------------------------------")
    factory3 = TheFactory3()
    dialog3 = factory3.createDialog()
    animal3 = factory3.createAnimal()
    print(dialog3.render())
    print(animal3.speak())
    print("--------------------------------")
    print("All done!")
    print("--------------------------------")
"""