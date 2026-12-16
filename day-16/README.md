# Day 16: Min Stack

## 做法

实现一个能 O(1) 返回最小值的栈：每个元素入栈时，连同“到目前为止的最小值”一起存成一对。出栈时上一层的最小值自然恢复，不需要重新扫描。

- `push` / `pop` / `top` / `get_min` 都是 O(1)；
- 空栈调用 `pop` / `top` / `get_min` 会抛 `IndexError`。

## 运行方法

```bash
python3 day-16/min_stack.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
