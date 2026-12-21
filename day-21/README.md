# Day 21: Coin Change

## 做法

动态规划：dp[a] 是凑出金额 a 的最少硬币数，从 0 往上算，每枚硬币都能把 dp[a-coin] 延伸一步。贪心在这里会出错（如 [1,3,4] 凑 6），DP 不会。

## 运行方法

```bash
python3 day-21/coin_change.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
