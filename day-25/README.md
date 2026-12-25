# Day 25: Roman to Integer

## 做法

从左往右扫：当前符号比下一个小（如 IV、IX、XL）就减去它，否则加上它。一遍即可处理所有减法组合。

## 运行方法

```bash
python3 day-25/roman_to_int.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
