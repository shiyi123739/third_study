class Animal:
    """动物基类 - 演示类与对象和封装"""
    
    def __init__(self, name, age, species):
        # 封装：使用属性控制访问（Python中没有真正的私有，通过约定实现）
        self._name = name        # 保护属性
        self._age = age          # 保护属性  
        self._species = species  # 保护属性
        
    # 封装：通过属性装饰器控制访问
    @property
    def name(self):
        """获取名字 - 封装数据访问"""
        return self._name
    
    @name.setter
    def name(self, value):
        """设置名字 - 封装数据验证"""
        if value and isinstance(value, str):
            self._name = value
        else:
            raise ValueError("名字必须是非空字符串")
    
    @property
    def age(self):
        return self._age
    
    def make_sound(self):
        """虚方法 - 为多态做准备"""
        print(f"{self._name}发出某种声音")
    
    def __str__(self):
        """字符串表示 - 封装对象展示逻辑"""
        return f"{self._species}动物：{self._name}，年龄：{self._age}"


class Dog(Animal):
    """狗类 - 演示继承和多态"""
    
    def __init__(self, name, age, breed):
        # 继承：调用父类构造函数
        super().__init__(name, age, "犬科")
        self._breed = breed  # 子类特有属性
    
    # 多态：重写父类方法
    def make_sound(self):
        print(f"{self.name}汪汪叫！")
    
    # 子类特有方法
    def fetch(self):
        print(f"{self.name}正在接飞盘")
    
    def __str__(self):
        # 继承并扩展父类方法
        return f"{super().__str__()}，品种：{self._breed}"


class Cat(Animal):
    """猫类 - 演示继承和多态"""
    
    def __init__(self, name, age):
        # 继承：调用父类构造函数
        super().__init__(name, age, "猫科")
    
    # 多态：不同的实现
    def make_sound(self):
        print(f"{self.name}喵喵叫！")


def animal_concert(animals):
    """演示多态的函数"""
    print("\n=== 动物音乐会开始 ===")
    for animal in animals:
        # 多态：同一接口，不同行为
        animal.make_sound()


# 演示代码
if __name__ == "__main__":
    # 类与对象：创建具体实例
    my_dog = Dog("旺财", 3, "金毛")
    my_cat = Cat("咪咪", 2)
    
    # 封装：通过属性访问数据
    print(my_dog)
    print(my_cat)
    
    # 测试封装的数据验证
    try:
        my_dog.name = ""  # 这会触发验证错误
    except ValueError as e:
        print(f"设置名字错误：{e}")
    
    # 多态演示
    animals = [my_dog, my_cat]
    animal_concert(animals)
    
    # 子类特有方法
    my_dog.fetch()
    
    # 演示继承关系
    print(f"\nmy_dog 是 Animal 的实例：{isinstance(my_dog, Animal)}")
    print(f"my_dog 是 Dog 的实例：{isinstance(my_dog, Dog)}")