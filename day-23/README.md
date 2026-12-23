# Day 23: Longest Common Prefix

## 做法

拿第一个字符串当候选前缀，逐个与后面的字符串比，不匹配就从末尾砍一位，直到全部以它开头或砍空为止。

## 运行方法

```bash
python3 day-23/longest_common_prefix.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
