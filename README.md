# pairwise-photo-viewer-gesture

## 领域

应用开发

## 主题

图片查看器缩放与关闭

## 说明

缩放按图片坐标、关闭按缩放层级、返回按锚点定位。

## 目录

- `mobile/__init__.py`
- `mobile/photoview.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_photoview.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
