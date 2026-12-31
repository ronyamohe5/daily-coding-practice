# Day 31: Best Time to Buy and Sell Stock

## 做法

一遍扫描，记住到目前为止的最低价；每天若卖出，利润就是当天价格减这个最低价，全程保留最大值。不用两两比较。

## 运行方法

```bash
python3 day-31/max_profit.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
