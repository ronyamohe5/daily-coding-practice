# Day 29: Longest Substring Without Repeating Characters

## 做法

滑动窗口：右边界逐个字符推进，窗口内出现重复时把左边界跳到上次出现位置之后，全程记录窗口最大长度。

## 运行方法

```bash
python3 day-29/longest_substring.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
