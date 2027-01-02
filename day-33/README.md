# Day 33: Product of Array Except Self

## 做法

不用除法、两遍扫描：先把每个位置左边所有数的乘积存进去，再从右往左扫，乘上右边所有数的乘积，得到除自身外全部数的乘积。

## 运行方法

```bash
python3 day-33/product_except_self.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
