#!/usr/bin/env python3
"""
Real-ESRGAN 环境配置脚本
自动检测和安装所需依赖，下载预训练模型
"""

import os
import sys
import subprocess
import urllib.request
from pathlib import Path

def run_command(command, description, check=True):
    """运行命令并显示进度"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=check, 
                              capture_output=True, text=True)
        if result.stdout:
            print(f"✅ {description}完成")
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description}失败: {e}")
        if e.stderr:
            print(f"错误信息: {e.stderr}")
        return False, e.stderr

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    print(f"🐍 Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("⚠️ Real-ESRGAN需要Python 3.7或更高版本")
        return False
    return True

def check_gpu():
    """检查GPU可用性"""
    try:
        import torch
        if torch.cuda.is_available():
            gpu_count = torch.cuda.device_count()
            gpu_name = torch.cuda.get_device_name(0) if gpu_count > 0 else "Unknown"
            print(f"🎮 检测到GPU: {gpu_name} (共{gpu_count}个)")
            return True
        else:
            print("💻 未检测到GPU，将使用CPU推理（速度较慢）")
            return False
    except ImportError:
        print("⚠️ PyTorch未安装，无法检测GPU")
        return False

def install_dependencies():
    """安装依赖包"""
    print("\n📦 安装依赖包...")
    
    # 基础包
    basic_packages = [
        "basicsr>=1.4.2",
        "facexlib>=0.2.5", 
        "gfpgan>=1.3.5",
        "numpy",
        "opencv-python",
        "Pillow",
        "tqdm"
    ]
    
    # PyTorch安装（根据系统选择）
    torch_command = "pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu"
    
    # 检查是否有CUDA
    try:
        result = subprocess.run("nvidia-smi", shell=True, capture_output=True)
        if result.returncode == 0:
            print("🎮 检测到NVIDIA GPU，安装CUDA版本PyTorch...")
            torch_command = "pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118"
        else:
            print("💻 未检测到NVIDIA GPU，安装CPU版本PyTorch...")
    except:
        print("💻 安装CPU版本PyTorch...")
    
    # 安装PyTorch
    success, _ = run_command(torch_command, "安装PyTorch")
    if not success:
        print("⚠️ PyTorch安装失败，尝试基础安装...")
        run_command("pip install torch torchvision", "安装PyTorch (fallback)")
    
    # 安装其他依赖
    for package in basic_packages:
        success, _ = run_command(f"pip install {package}", f"安装{package.split('>=')[0]}")
        if not success:
            print(f"⚠️ {package}安装失败，可能影响功能")

def download_models():
    """下载预训练模型"""
    print("\n🏗️ 下载预训练模型...")
    
    models = {
        "RealESRGAN_x4plus.pth": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth",
        "RealESRGAN_x4plus_anime_6B.pth": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth",
        "RealESRGAN_x2plus.pth": "https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth"
    }
    
    weights_dir = Path("weights")
    weights_dir.mkdir(exist_ok=True)
    
    for model_name, url in models.items():
        model_path = weights_dir / model_name
        
        if model_path.exists():
            print(f"✅ {model_name} 已存在，跳过下载")
            continue
        
        try:
            print(f"📥 下载 {model_name}...")
            urllib.request.urlretrieve(url, model_path)
            print(f"✅ {model_name} 下载完成")
        except Exception as e:
            print(f"❌ {model_name} 下载失败: {e}")
            print(f"   可手动下载: {url}")

def verify_installation():
    """验证安装"""
    print("\n🔍 验证安装...")
    
    try:
        # 测试基础导入
        import torch
        import cv2
        import numpy as np
        from PIL import Image
        print("✅ 基础库导入成功")
        
        # 测试Real-ESRGAN导入
        try:
            from realesrgan import RealESRGANer
            print("✅ Real-ESRGAN导入成功")
        except ImportError as e:
            print(f"❌ Real-ESRGAN导入失败: {e}")
            print("🔧 尝试安装Real-ESRGAN包...")
            run_command("pip install realesrgan", "安装realesrgan包")
        
        # 检查GPU
        check_gpu()
        
        # 检查模型文件
        weights_dir = Path("weights")
        model_files = list(weights_dir.glob("*.pth"))
        if model_files:
            print(f"✅ 找到 {len(model_files)} 个模型文件")
            for model in model_files:
                print(f"   - {model.name}")
        else:
            print("⚠️ 未找到模型文件，请运行模型下载")
        
        return True
        
    except Exception as e:
        print(f"❌ 验证失败: {e}")
        return False

def create_test_script():
    """创建测试脚本"""
    test_script = '''#!/usr/bin/env python3
"""
Real-ESRGAN 快速测试脚本
"""

import os
import sys
from pathlib import Path

def test_basic_import():
    """测试基础导入"""
    try:
        import torch
        import cv2
        import numpy as np
        from PIL import Image
        from realesrgan import RealESRGANer
        print("✅ 所有依赖导入成功")
        return True
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False

def test_model_loading():
    """测试模型加载"""
    try:
        from realesrgan import RealESRGANer
        from basicsr.archs.rrdbnet_arch import RRDBNet
        
        # 检查模型文件
        model_path = "weights/RealESRGAN_x4plus.pth"
        if not os.path.exists(model_path):
            print("❌ 模型文件不存在，请先运行 python3 setup_env.py")
            return False
        
        # 尝试加载模型
        model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
        upsampler = RealESRGANer(
            scale=4,
            model_path=model_path,
            model=model,
            tile=0,
            tile_pad=10,
            pre_pad=0,
            half=False
        )
        print("✅ 模型加载成功")
        return True
        
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        return False

def test_inference():
    """测试推理功能"""
    try:
        # 检查测试图像
        input_dir = Path("inputs")
        test_images = list(input_dir.glob("*.jpg")) + list(input_dir.glob("*.png"))
        
        if not test_images:
            print("❌ 未找到测试图像")
            return False
        
        test_image = test_images[0]
        print(f"🖼️ 使用测试图像: {test_image.name}")
        
        # 运行推理
        import subprocess
        cmd = f"python3 inference_realesrgan.py -i {test_image} -o test_output -n RealESRGAN_x4plus"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ 推理测试成功")
            print("📁 结果保存在 test_output/ 目录")
            return True
        else:
            print(f"❌ 推理测试失败: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ 推理测试异常: {e}")
        return False

def main():
    """主测试函数"""
    print("=== Real-ESRGAN 测试 ===\\n")
    
    # 基础导入测试
    if not test_basic_import():
        print("\\n❌ 基础测试失败，请检查依赖安装")
        return
    
    # 模型加载测试
    if not test_model_loading():
        print("\\n❌ 模型测试失败，请检查模型文件")
        return
    
    # 推理测试
    if test_inference():
        print("\\n🎉 所有测试通过！Real-ESRGAN可以正常使用")
        print("\\n下一步:")
        print("  python3 inference_realesrgan.py -i inputs -o results")
    else:
        print("\\n⚠️ 推理测试失败，但基础功能可用")

if __name__ == "__main__":
    main()
'''
    
    with open("test_realesrgan.py", "w", encoding="utf-8") as f:
        f.write(test_script)
    
    print("✅ 创建测试脚本: test_realesrgan.py")

def main():
    """主配置函数"""
    print("=== Real-ESRGAN 环境配置 ===\n")
    
    # 检查Python版本
    if not check_python_version():
        return False
    
    # 安装依赖
    install_dependencies()
    
    # 下载模型
    download_models()
    
    # 验证安装
    if verify_installation():
        print("\n🎉 环境配置完成!")
        
        # 创建测试脚本
        create_test_script()
        
        print("\n📋 接下来可以:")
        print("  1. 运行测试: python3 test_realesrgan.py")
        print("  2. 处理图像: python3 inference_realesrgan.py -i inputs -o results")
        print("  3. 查看帮助: python3 inference_realesrgan.py --help")
        
        return True
    else:
        print("\n❌ 环境配置未完全成功，请检查错误信息")
        return False

if __name__ == "__main__":
    main()