
from abc import ABC, abstractmethod

"""
python 类基础
"""
class TheBasicClassToPython:
    def __init__(self, name: str, age: int):
        # python的公有成员，也就是对外开放的属性
        self.name = name
        self.age = age
        # python的私有成员,以双下划线开头
        self.__balance = 0
        self.__score = 0
    
    # balance可读写，等同于下面的 get_balance
    @property
    def balance(self) -> int:
        return self.__balance
    
    # balance可写，等同于 set_balance
    @balance.setter
    def balance(self, balance: int) -> None:
        self.__balance = balance
    
    
    # score只读，等同于下面的 get_score
    @property
    def score(self) -> int:
        return self.__score
    
    
    def get_score(self) -> int:
        return self.__score
    
    # python的公开方法
    def deposit(self, account: int) -> None:
        """
        存款
        """
        if account < 0:
            return
        self.__balance += account
        self.__update_score(account*100)
        
    def withdraw(self, account: int) -> None:
        """
        提现
        """
        if account < 0:
            return
        self.__balance -= account
        self.__update_score(-account*100)
        
    def toString(self):
        print(f"name: {self.name}, age: {self.age}, balance: {self.__balance}, score: {self.__score}")
    
    # python的私有方法,以双下划线开头
    def __update_score(self, score:int) -> None:
        self.__score += score



# python的抽象类，也能当做接口使用
class Animal(ABC):
    @abstractmethod
    def speak(self) -> str:
        pass
    
class Dog(Animal):
    def speak(self) -> str:
        return "汪汪汪~~"
    
class Cat(Animal):
    def speak(self) -> str:
        return "喵喵喵~~"
    
class Duck(Animal):
    def speak(self) -> str:
        return "嘎嘎嘎~~"
    

# 定义一个基础的弹窗类型
class BasicDialog(ABC):
    @abstractmethod
    def render(self):
        pass
    
    @abstractmethod
    def onClick(self):
        pass

class WindowsDialog(BasicDialog):
    def render(self):
        print("WindowsDialog render")
    
    def onClick(self):
        print("WindowsDialog onClick")

class WebDialog(BasicDialog):
    def render(self):
        print("WebDialog render")
    
    def onClick(self):
        print("WebDialog onClick")

class MacDialog(BasicDialog):
    def render(self):
        print("MacDialog render")
    
    def onClick(self):
        print("MacDialog onClick")
