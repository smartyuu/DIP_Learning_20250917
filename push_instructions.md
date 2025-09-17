# Real-ESRGAN 项目推送说明

## 当前状态
✅ 已成功替换项目内容为 Real-ESRGAN  
✅ 已设置远程仓库为: https://github.com/smartyuu/DIP_Learning_20250917.git  
✅ 已将分支重命名为 main  

## 推送到 GitHub 的方法

### 方法1: 使用个人访问令牌 (推荐)

1. 在 GitHub 上创建个人访问令牌:
   - 访问: https://github.com/settings/tokens
   - 点击 "Generate new token (classic)"
   - 选择权限: `repo` (完整仓库访问权限)
   - 生成并复制令牌

2. 使用令牌推送:
```bash
git push -f https://YOUR_USERNAME:YOUR_TOKEN@github.com/smartyuu/DIP_Learning_20250917.git main
```

### 方法2: 使用 SSH 密钥

1. 生成 SSH 密钥:
```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
```

2. 添加到 GitHub:
   - 复制公钥: `cat ~/.ssh/id_ed25519.pub`
   - 在 GitHub Settings > SSH keys 中添加

3. 更改远程 URL 并推送:
```bash
git remote set-url origin git@github.com:smartyuu/DIP_Learning_20250917.git
git push -f origin main
```

### 方法3: 直接在命令行中输入凭据

```bash
git push -f origin main
# 然后输入你的 GitHub 用户名和密码/令牌
```

## 验证推送成功

推送成功后，访问你的仓库查看:
https://github.com/smartyuu/DIP_Learning_20250917

## Real-ESRGAN 项目说明

这是一个图像超分辨率项目，主要特点:
- 使用深度学习技术提升图像分辨率
- 支持真实场景图像的超分辨率处理
- 包含预训练模型和推理脚本

## 快速开始

1. 安装依赖:
```bash
pip install -r requirements.txt
```

2. 下载预训练模型:
```bash
python scripts/download_models.py
```

3. 运行超分辨率:
```bash
python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs -o results
```

详细使用说明请参考 README.md 文件。