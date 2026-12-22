# Day 22: Move Zeroes

## 做法

双指针：write 指向下一个非零元素该放的位置，读到非零就与 write 处交换。非零相对顺序不变，零自然沉到末尾。

## 运行方法

```bash
python3 day-22/move_zeroes.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
