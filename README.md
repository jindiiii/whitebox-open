# 《白盒 WhiteBox》Open Repository

> **底层逻辑已开源，判断归你。**

`whitebox-open/` 是《白盒 WhiteBox》的公开协同仓库骨架：仅承载经核验的公开机制拆解索引、开源数据源引用规范、可复用合规品牌物料说明以及脱敏发布门禁脚本。

## 仓库结构
- [DATA_SOURCES_INDEX.md](DATA_SOURCES_INDEX.md) — 公开机制拆解与数据源引用索引规范（强制事实三分）
- [COMPLIANT_ASSETS.md](COMPLIANT_ASSETS.md) — 可复用品牌视觉物料规格说明与媒体合规约束（SOF0 / 零 WebP / 零二维码）
- [PUBLISHING_RULES.md](PUBLISHING_RULES.md) — 公开仓脱敏与发布红线
- [scripts/check_public_safety.py](scripts/check_public_safety.py) — 公开仓独立零依赖安全与零二进制校验器

## 公私边界声明
- 本仓库**不存放**任何密钥、API Token、账号密码、2FA 种子、Cookie、运行日志、本地机器绝对路径、未脱敏个人隐私或未授权内部草稿。
- 本仓库**不提交**任何音视频或图片二进制文件；合规视觉母版由独立发行渠道或归档目录分发，并附 SHA-256 校验值供核对。

## 本地快速校验
```bash
python -B scripts/check_public_safety.py
```
