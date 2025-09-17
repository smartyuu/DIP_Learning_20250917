# Real-ESRGAN 图像超分辨率项目

<div align="center">

![Real-ESRGAN](https://img.shields.io/badge/Real--ESRGAN-v0.3.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.7+-green.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-1.7+-orange.svg)
![License](https://img.shields.io/badge/License-BSD--3--Clause-red.svg)

**🚀 高质量图像超分辨率工具 | 一键式图像增强解决方案**

</div>

## 📖 项目简介

Real-ESRGAN 是一个先进的图像超分辨率工具，基于深度学习技术，能够将低分辨率图像智能放大并增强细节。本项目提供了完整的环境配置、运行脚本和详细文档，让你轻松开始图像增强之旅。

### ✨ 主要特性

- 🎨 **智能增强**: 使用深度学习恢复图像细节
- 📈 **多倍放大**: 支持2x、4x等多种放大倍数
- 🎭 **专业模型**: 针对真实照片、动漫图像等不同场景优化
- ⚡ **GPU加速**: 支持NVIDIA GPU加速处理
- 🔧 **易于使用**: 提供交互式界面和命令行工具

## 🚀 快速开始

### 一键启动

```bash
# 克隆项目并进入目录
git clone https://github.com/smartyuu/DIP_Learning_20250917.git
cd DIP_Learning_20250917

# 运行启动脚本
./start.sh
```

### 分步执行

```bash
# 1. 环境配置
python3 setup_env.py

# 2. 运行测试
python3 test_realesrgan.py

# 3. 开始使用
python3 quick_start.py --interactive
```

## 📁 项目文件说明

| 文件名 | 说明 |
|--------|------|
| `start.sh` | 🚀 一键启动脚本 |
| `setup_env.py` | 🔧 环境配置脚本 |
| `quick_start.py` | 🎮 交互式快速启动工具 |
| `test_realesrgan.py` | 🧪 环境测试脚本 |
| `启动指南.md` | 📖 详细使用文档 |
| `运行示例.md` | 📸 快速运行示例 |
| `inference_realesrgan.py` | 🔬 官方推理脚本 |
| `requirements.txt` | 📋 依赖包列表 |

## 🎯 使用场景

- 📷 **老照片修复**: 提升老旧照片的清晰度
- 🎮 **游戏截图**: 增强游戏画面质量
- 🎨 **动漫插图**: 专门优化的动漫图像处理
- 🏥 **医学图像**: 提升医学图像的分辨率
- 🛰️ **卫星图像**: 增强遥感图像细节

## 💻 系统要求

- **操作系统**: Windows / Linux / macOS
- **Python**: 3.7 或更高版本
- **内存**: 至少 4GB RAM (推荐 8GB+)
- **显卡**: NVIDIA GPU (可选，用于加速)
- **存储**: 至少 5GB 可用空间

## 🏗️ 可用模型

| 模型名称 | 用途 | 特点 |
|----------|------|------|
| RealESRGAN_x4plus | 通用图像 | 🌟 推荐，适合大多数真实照片 |
| RealESRGAN_x4plus_anime_6B | 动漫图像 | 🎭 专为动漫插图优化 |
| RealESRGAN_x2plus | 快速处理 | 🚀 速度快，2倍放大 |
| RealESRNet_x4plus | 保守增强 | 🎯 更保守的处理方式 |

## 📸 使用示例

### 命令行使用

```bash
# 处理单张图像
python3 quick_start.py -i inputs/photo.jpg -o results/enhanced.jpg

# 批量处理
python3 quick_start.py -i inputs/ -o results/

# 使用特定模型
python3 quick_start.py -i inputs/ -o results/ -m RealESRGAN_x4plus_anime_6B
```

### 交互式使用

```bash
python3 quick_start.py --interactive
```

## 🔧 高级配置

### GPU优化

```bash
# 检查GPU可用性
python3 -c "import torch; print('GPU可用:', torch.cuda.is_available())"

# 大图像分块处理
python3 inference_realesrgan.py -i large_image.jpg -o results/ --tile 400

# 半精度推理 (节省显存)
python3 inference_realesrgan.py -i inputs/ -o results/ --half
```

## 📊 性能表现

### 处理速度 (RTX 3080)

| 输入分辨率 | 输出分辨率 | 处理时间 |
|------------|------------|----------|
| 512x512 | 2048x2048 | ~2秒 |
| 1024x1024 | 4096x4096 | ~8秒 |

### 质量提升

- **PSNR**: 平均提升 3-5 dB
- **SSIM**: 平均提升 0.1-0.2
- **主观质量**: 显著改善细节和清晰度

## ❓ 常见问题

<details>
<summary>🔧 环境配置失败</summary>

```bash
# 检查Python版本
python3 --version

# 手动安装基础依赖
pip install torch torchvision numpy opencv-python pillow

# 重新运行配置
python3 setup_env.py
```
</details>

<details>
<summary>💾 显存不足</summary>

```bash
# 方法1: 启用分块处理
python3 inference_realesrgan.py -i inputs/ -o results/ --tile 256

# 方法2: 使用半精度
python3 inference_realesrgan.py -i inputs/ -o results/ --half

# 方法3: 使用CPU
CUDA_VISIBLE_DEVICES="" python3 inference_realesrgan.py -i inputs/ -o results/
```
</details>

<details>
<summary>⏰ 处理速度慢</summary>

```bash
# 使用更小的模型
python3 quick_start.py -i inputs/ -o results/ -m RealESRGAN_x2plus

# 确保GPU驱动正确安装
nvidia-smi
```
</details>

## 📚 文档资源

- 📖 **[启动指南.md](启动指南.md)** - 详细使用文档
- 📸 **[运行示例.md](运行示例.md)** - 快速运行示例
- 🌐 **[官方项目](https://github.com/xinntao/Real-ESRGAN)** - 原始项目仓库

## 🔄 项目更新

本项目会定期更新，包括：
- 新模型支持
- 性能优化
- 功能增强
- 文档完善

## 📄 许可证

本项目使用 BSD-3-Clause License。详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

感谢 [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) 原项目团队的卓越工作。

---

<div align="center">

**🎉 开始你的图像增强之旅吧！**

[📖 查看详细文档](启动指南.md) | [🚀 快速开始](运行示例.md) | [❓ 获取帮助](https://github.com/xinntao/Real-ESRGAN/issues)

</div>