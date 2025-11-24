#include <iostream>
#include <string>
using namespace std;

// 1. 类与对象示例：动物基类
class Animal {
private:
    // 封装：私有成员，外部不能直接访问
    string name;
    int age;

protected:
    // 封装：保护成员，子类可以访问
    string species;

public:
    // 构造函数：体现类与对象的实例化
    Animal(string n, int a, string s) : name(n), age(a), species(s) {}
    
    // 封装：公共接口，控制对私有成员的访问
    string getName() const { return name; }
    void setName(string n) { name = n; }
    
    // 虚函数：为多态做准备
    virtual void makeSound() {
        cout << name << "发出某种声音" << endl;
    }
    
    // 虚析构函数：确保正确释放资源
    virtual ~Animal() {}
};

// 2. 继承示例：狗类继承自动物类
class Dog : public Animal {
private:
    string breed;
    
public:
    // 继承：调用父类构造函数
    Dog(string n, int a, string b) : Animal(n, a, "犬科"), breed(b) {}
    
    // 3. 多态示例：重写父类方法
    void makeSound() override {
        cout << getName() << "汪汪叫！" << endl;
    }
    
    // 子类特有方法
    void fetch() {
        cout << getName() << "正在接飞盘" << endl;
    }
};

// 继承示例：猫类继承自动物类
class Cat : public Animal {
public:
    Cat(string n, int a) : Animal(n, a, "猫科") {}
    
    // 多态：不同的子类对同一方法有不同的实现
    void makeSound() override {
        cout << getName() << "喵喵叫！" << endl;
    }
};

// 演示多态的函数
void animalConcert(Animal* animals[], int count) {
    cout << "\n=== 动物音乐会开始 ===" << endl;
    for (int i = 0; i < count; i++) {
        // 多态：同一接口，不同行为
        animals[i]->makeSound();
    }
}

int main() {
    // 类与对象：创建具体实例
    Dog myDog("旺财", 3, "金毛");
    Cat myCat("咪咪", 2);
    
    // 封装：通过公共方法访问私有成员
    cout << "狗的名字：" << myDog.getName() << endl;
    cout << "猫的名字：" << myCat.getName() << endl;
    
    // 多态演示
    Animal* animals[] = {&myDog, &myCat};
    animalConcert(animals, 2);
    
    // 子类特有方法
    myDog.fetch();
    
    return 0;
}