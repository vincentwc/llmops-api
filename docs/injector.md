# Injector 用法笔记：构造函数注入

这份笔记对应仓库根目录的 [`test.py`](../test.py)，库版本是 `injector` 0.24.0。它只记录这个文件里已经发生的事。

## 示例

```python
from injector import Injector, inject


class A:
    name: str = "llmops"

@inject
class B:
    def __init__(self, a: A):
        self.a = a

    def print(self):
        print(f"Class A的name:{self.a.name}")


injector = Injector()
b = injector.get(B)
b.print()
```

运行：

```bash
uv run python test.py
```

输出：

```text
Class A的name:llmops
```

## 这段代码在做什么

`B` 自己不创建 `A`。它只在构造函数里声明“我需要一个 `A`”。`Injector` 是容器，`injector.get(B)` 是这次请求的根。容器创建 `B` 时，发现构造函数还缺 `A`，就再创建一个 `A` 传进去。`b.print()` 读到的是 `A` 的类属性 `name`。

这里有三个角色：

| 代码 | 角色 |
| --- | --- |
| `class A` | 普通类。没有 `@inject`，也没有向容器注册 |
| `@inject class B` | 声明构造参数 `a` 由容器提供 |
| `Injector()` | 容器。`get(B)` 是唯一一次向容器要对象 |

## 调用过程

1. `@inject` 写在类上时，会转去装饰这个类的 `__init__`。效果和直接写在构造函数上相同。
2. 装饰器读取 `__init__` 的类型注解，记到 `B.__init__.__bindings__`。这个文件里的结果是 `{'a': A}`。参数名 `a` 只是字典的键，容器认的是类型 `A`。
3. `Injector()` 不传模块。它内部的 `Binder` 默认 `auto_bind=True`：某个具体类还没有手动绑定时，容器会用这个类自己来创建实例。
4. `injector.get(B)` 找不到 `B` 的手动绑定，于是自动生成一个 `ClassProvider(B)`。默认作用域是 `NoScope`，它不缓存对象，每次都新建。
5. `ClassProvider` 通过 `create_object(B)` 创建 `B`，再用 `call_with_injection` 调用 `B.__init__`。
6. 调用前，容器根据 `__bindings__` 先执行 `get(A)`。`A` 同样没有手动绑定，于是再自动创建一个 `A()`。`A.__init__` 没有参数，所以这里不再继续注入。
7. 容器把这个 `A` 作为参数 `a` 传给 `B.__init__`。`self.a = a` 之后，`b.print()` 打印 `self.a.name`。

对应关系：

```text
injector.get(B)
  -> 创建 B
    -> B.__init__(a: A) 需要 A
      -> injector.get(A)
        -> 创建 A()
      -> B(a=这个 A)
  -> b.print()
```

## 这个文件已经说明的规则

**注入靠类型注解，不靠参数名。** `a: A` 里的 `A` 决定容器去要什么。把参数改名，只要注解仍是 `A`，容器的选择不变。

**`name` 不是被注入的字段。** `name: str = "llmops"` 是普通类属性。`injector` 不做成员注入，也不会因为这个注解去创建一个 `str`。

**只向容器要根对象。** 业务代码里出现一次 `injector.get(B)` 就够了。`A` 是 `B` 的依赖，由容器在构造 `B` 时递归解析。

**没有全局容器。** 直接调用 `B()` 会失败：

```text
TypeError: B.__init__() missing 1 required positional argument: 'a'
```

`@inject` 只是标记，不会把 `a` 变成可选参数，也不会偷偷找一个全局 `Injector`。

**构造函数仍然可以手写调用。** `B(A())` 能正常得到 `name == "llmops"`。容器是可选的组装方式，不是实例化 `B` 的唯一方式。

**默认每次都是新对象。** 连续两次 `injector.get(B)`，得到的是两个不同的 `B`，各自持有不同的 `A`。这个文件没有声明单例。

## 这个文件还没有用到的能力

下面这些不在 `test.py` 里，后续笔记再单独记：

- `binder.bind` 和 `Module`：把接口绑定到另一个实现，或绑定到一个现成实例
- `@singleton`：让同一个 `Injector` 里多次 `get` 返回同一个对象
- `@provider`：用函数决定某个类型怎么创建
- `Inject` 和 `NoInject`：只标记某一个参数要注入，或明确排除某一个参数
