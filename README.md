# 希沃白板 · 默认开启形状识别配置工具

让**希沃白板 5（EasiNote5）**和/或**希沃轻白板（EasiNote5C）**在启动时**默认进入「形状识别笔」模式**——无需每次手动切换。本工具**只改配置**，不替换任何 DLL、不注入进程，随时可一键恢复默认状态。

> 配套仓库：形状补丁本身见 `seewo-shape-patch-versions`。本仓库只负责“默认开启/恢复”这一件事，可独立使用。

## 原理

希沃用 Coin 格式的 `Configs.fkv` 保存设置。形状识别笔的模式由键 `DefaultPenMode` 决定：

```
DefaultPenMode
FastCreateShapeInkRecognizerMode
>
```

软件默认**没有**这个键（即默认关闭形状识别）。本工具：

- **开启**：写入上述记录；
- **恢复默认**：删除该记录块，回到软件原始状态。

配置文件位置（运行时从 `%APPDATA%` 自动定位）：

| 产品 | 路径 |
| --- | --- |
| 希沃白板 5 | `%APPDATA%\Seewo\EasiNote5\Data\Configs.fkv` |
| 希沃轻白板 | `%APPDATA%\Seewo\EasiNote5C\Data\Configs.fkv` |

## 使用

双击相应 `.cmd`，或命令行：

```bat
python shape_config.py status           :: 查看当前状态
python shape_config.py apply            :: 两个产品都开启
python shape_config.py apply en5        :: 只开启白板5
python shape_config.py apply 5c         :: 只开启轻白板
python shape_config.py revert           :: 两个产品都恢复默认（移除该键）
python shape_config.py revert en5       :: 只恢复白板5
```

| 脚本 | 作用 |
| --- | --- |
| `enable.cmd` | 一键开启（两个产品） |
| `restore-default.cmd` | 一键恢复默认状态 |
| `status.cmd` | 查看当前是否已开启 |

> **建议**：操作前先关闭对应的希沃软件——部分程序退出时会用内存中的设置覆盖配置文件，导致改动丢失。开启后重启软件生效。

## 特性

- **零第三方依赖**：仅用 Python 标准库，`-S` 模式下也能运行。
- **幂等**：重复 apply 不会产生重复记录（先清除旧记录再写）。
- **安全回退**：revert 只是移除 `DefaultPenMode` 一条记录，不动其他任何设置。
- **不含用户数据**：本仓库**不包含**任何 `Configs.fkv` 副本（其中可能含登录 token 等个人信息），脚本在运行时读取本机配置。

## 与补丁的关系

- 想让“画出的直线被标准化为规则直线”：需要 `seewo-shape-patch-versions` 中的 **patched DLL**（替换 `Cvte.Paint.Shell.dll`）。
- 只想让软件**默认停在形状识别笔**：用本仓库即可，不碰 DLL。
- 两者可叠加：先装补丁 DLL，再用本工具开启默认模式。

## 许可与说明

本项目为个人学习/工具记录；希沃相关商标与知识产权归原作者所有。修改配置前建议自行备份 `Configs.fkv`。
