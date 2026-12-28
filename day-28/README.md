# Day 28: First Unique Character

## 做法

先用 Counter 数清每个字符出现几次，再从头扫一遍，第一个计数为 1 的就是答案；没有则返回 -1。

## 运行方法

```bash
python3 day-28/first_unique_char.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
