# Day 24: Remove Duplicates

## 做法

双指针：write 是已去重前缀的末尾。数组有序，所以只需和上一个保留的值比，不同才保留并写入 write 处。返回新长度，前 k 个元素即结果。

## 运行方法

```bash
python3 day-24/remove_duplicates.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
