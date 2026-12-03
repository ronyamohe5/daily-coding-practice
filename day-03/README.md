# Day 3: Palindrome Check

## 做法

判断一个字符串是否为回文：忽略大小写、空格和标点，只保留字母和数字，
然后比较正向与反向是否相同。

- 用正则 `[^a-z0-9]` 去掉非字母数字字符，并把文本转成小写；
- 比较清理后的字符串与其反转 `cleaned[::-1]` 是否相等；
- `is_palindrome` 返回布尔值，`main` 用几个例子演示结果。

## 运行方法

```bash
python3 day-03/palindrome_check.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
