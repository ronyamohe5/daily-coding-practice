# Day 26: Climbing Stairs

## 做法

每步爬 1 或 2 级，所以 ways(n) = ways(n-1) + ways(n-2)。只保留最近两个值滚动更新，不用整张表。

## 运行方法

```bash
python3 day-26/climb_stairs.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
