# Day 10: Balanced Parentheses

## 做法

用栈判断一串括号是否配对：左括号入栈，右括号出栈比对，配对不上或最后栈非空都算不平衡。

- 遇到 `([{` 就入栈；
- 遇到 `)]}` 就弹出栈顶比对，栈空或不匹配即返回 False；
- 扫完后栈为空才算平衡。

## 运行方法

```bash
python3 day-10/balanced_parentheses.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
