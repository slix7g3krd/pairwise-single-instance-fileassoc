# pairwise-single-instance-fileassoc

## 领域

应用开发

## 主题

单实例与文件关联打开

## 说明

启动按单实例、激活按前置、拖放按透传。

## 目录

- `desktop/__init__.py`
- `desktop/singleinst.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_singleinst.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
