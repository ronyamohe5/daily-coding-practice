# Day 9: Word Count

## 做法

用字典统计一段文本里每个单词出现的次数：忽略大小写和标点，只保留字母和数字。

- 用正则 `[a-z0-9]+` 把文本转小写后切成单词；
- 用 `collections.Counter` 统计每个单词的出现次数，`word_count` 返回字典；
- `most_common` 用 `Counter.most_common(n)` 返回出现最多的前 n 个单词。

## 运行方法

```bash
python3 day-09/word_count.py
```

文件末尾带少量 `assert` 自测，运行通过即表示自测全部通过。
