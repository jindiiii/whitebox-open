# 可复用合规品牌物料说明（COMPLIANT_ASSETS）

本文件记录《白盒 WhiteBox》v4 品牌视觉与音视频母版的公开技术规格，用于在各平台分发与跨团队复用时保持一致。音视频及图片二进制文件**不存入 Git**，仅通过受控归档或 Release 分发并核对 SHA-256。

## 1. 视觉识别基准（v4）
- **品牌标识**：`白盒` / `WHITEBOX`
- **核心标语**：`底层逻辑已开源，判断归你`
- **基准色板**：
  - 阳极氧化灰外壳（Anodized Gray）：`#54565C`
  - 磨砂白内芯（Frosted White Core）：`#FAF9F7` / `#F2F3F5`
  - 定位销强调色（Detent Pin）：`#E54D2E`

## 2. 合规物料清单与格式规范
| 资产文件名 | 类别 | 分辨率 / 帧率 | 硬性编码与合规要求 |
| :--- | :--- | :--- | :--- |
| `avatar_whitebox.jpg` | 头像 | `1024x1024` | **SOF0 Baseline JPEG (`0xFFC0`)**，4:2:0 (`22/11/11`)，零 WebP，零二维码 |
| `banner_yt_whitebox.jpg` | 频道横幅 | `2560x1440` | **SOF0 Baseline JPEG (`0xFFC0`)**，1546x423 安全区无溢色，零 WebP，零二维码 |
| `banner_wide_whitebox.jpg` | 宽屏横幅 | `2560x423` | **SOF0 Baseline JPEG (`0xFFC0`)**，1546px 居中安全区，零 WebP，零二维码 |
| `whitebox_bumper_1.5s.mp4` | 1.5s 片头 | `1920x1080@30fps` | H.264 (`yuv420p`) + AAC 音频，`-14.0 ± 0.5 LUFS`，真峰值 `≤ -1.0 dBTP` |
| `whitebox_outro_2.5s.mp4` | 2.5s 片尾 | `1920x1080@30fps` | H.264 (`yuv420p`) + AAC 音频，`-14.0 ± 0.5 LUFS`，真峰值 `≤ -1.0 dBTP` |
| `alpha_bumper_1.5s.mov` | 透明片头母版 | `1920x1080@30fps` | Apple ProRes 4444 (`yuva444p10le` / `yuva444p12le`) 含 Alpha 通道 |
| `alpha_bumper_1.5s_png/` | 透明片头序列 | `1920x1080` x 45 帧 | RGBA PNG 序列，四角完全透明 |
| `alpha_outro_2.5s_png/` | 透明片尾序列 | `1920x1080` x 75 帧 | RGBA PNG 序列，四角完全透明 |

## 3. 分发与复用硬红线
1. 所有静态平台分发图必须为 **SOF0 Baseline JPEG（`0xFFC0`）**，严禁使用 Progressive JPEG（`0xFFC2`）或 `.webp`（含伪装后缀）。
2. 所有物料严禁包含任何二维码（QR Code）或未授权第三方字体/素材。
3. 复用或二次分发前，请对照发行清单中的 SHA-256 校验值验证完整性。
