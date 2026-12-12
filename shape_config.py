# -*- coding: utf-8 -*-
"""
希沃白板5 / 轻白板 —— 默认开启「形状识别笔」配置工具（零第三方依赖）

只修改配置文件 Configs.fkv 中的 DefaultPenMode 键，不替换任何 DLL、不注入进程：
  开启: DefaultPenMode = FastCreateShapeInkRecognizerMode
  恢复默认: 移除 DefaultPenMode 记录（软件原本默认关闭形状识别）

用法：
  python shape_config.py apply            # 为两个产品都开启
  python shape_config.py apply en5        # 只开白板5
  python shape_config.py apply 5c         # 只开轻白板
  python shape_config.py revert           # 两个产品都恢复默认
  python shape_config.py status           # 查看当前状态

Coin 配置格式：每条记录为三行  key \n value \n >
"""
import os
import sys

KEY = "DefaultPenMode"
VALUE = "FastCreateShapeInkRecognizerMode"

# 产品 -> 配置路径（APPDATA 下）
PRODUCTS = {
    "en5": ("希沃白板5 (EasiNote5)", os.path.join("Seewo", "EasiNote5", "Data", "Configs.fkv")),
    "5c": ("希沃轻白板 (EasiNote5C)", os.path.join("Seewo", "EasiNote5C", "Data", "Configs.fkv")),
}


def config_path(rel):
    return os.path.join(os.environ.get("APPDATA", ""), rel)


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def strip_record(text):
    """移除已有的 DefaultPenMode 记录块（key/value/> 三行）。"""
    lines = text.split("\n")
    out, i = [], 0
    removed = False
    while i < len(lines):
        if (lines[i].strip() == KEY
                and i + 2 < len(lines)
                and lines[i + 2].strip() == ">"):
            i += 3
            removed = True
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out), removed


def apply_one(name, path):
    if not os.path.isfile(path):
        print("  [跳过] {} 配置不存在: {}".format(name, path))
        print("          （请先启动一次该软件生成配置，再重新运行本脚本）")
        return False
    text = read_text(path)
    base, _ = strip_record(text)
    if base and not base.endswith("\n"):
        base += "\n"
    block = "{}\n{}\n>\n".format(KEY, VALUE)
    if not base.strip() or base.endswith("\n"):
        new = base + block
    else:
        new = base + "\n" + block
    write_text(path, new)
    print("  [完成] {} 已开启默认形状识别".format(name))
    return True


def revert_one(name, path):
    if not os.path.isfile(path):
        print("  [跳过] {} 配置不存在: {}".format(name, path))
        return False
    text = read_text(path)
    new, removed = strip_record(text)
    if removed:
        write_text(path, new)
        print("  [完成] {} 已移除 DefaultPenMode（恢复默认关闭）".format(name))
    else:
        print("  [跳过] {} 本就没有 DefaultPenMode 记录".format(name))
    return True


def status_one(name, path):
    if not os.path.isfile(path):
        print("  [未安装] {} : 配置不存在 {}".format(name, path))
        return
    text = read_text(path)
    lines = text.split("\n")
    enabled = False
    for i, line in enumerate(lines):
        if line.strip() == KEY and i + 1 < len(lines):
            enabled = lines[i + 1].strip() == VALUE
            break
    print("  [{}] {} : {}".format(
        "开启" if enabled else "默认/关闭",
        name, path,
    ))


def targets(which):
    if which in ("all", ""):
        return list(PRODUCTS.items())
    if which in PRODUCTS:
        return [(which, PRODUCTS[which])]
    return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    action = sys.argv[1].lower()
    which = sys.argv[2].lower() if len(sys.argv) > 2 else "all"
    t = targets(which)
    if t is None:
        print("[失败] 未知产品:", which, "(可选 en5 / 5c / all)")
        return 1

    print("== 希沃白板形状识别默认模式 ==")
    print("操作:", action, "| 目标:", which)
    print()
    rc = 0
    if action == "apply":
        for _, (name, rel) in t:
            if not apply_one(name, config_path(rel)):
                rc = 2
    elif action == "revert":
        for _, (name, rel) in t:
            if not revert_one(name, config_path(rel)):
                rc = 2
    elif action == "status":
        for _, (name, rel) in t:
            status_one(name, config_path(rel))
    else:
        print(__doc__)
        return 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
