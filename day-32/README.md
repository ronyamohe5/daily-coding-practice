# Day 32: Majority Element

## 做法

Boyer-Moore 投票法：维护一个候选值和票数，相同就加一票，不同就抵消一票。真正的多数元素（超过一半）不可能被完全抵消，最后剩下的候选就是答案，只用常数额外空间。

## 运行方法

```bash
python3 day-32/majority_element.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
