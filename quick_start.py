#!/usr/bin/env python3
"""
Real-ESRGAN 快速启动脚本
提供简单易用的图像超分辨率功能
"""

import os
import sys
import argparse
from pathlib import Path

def check_environment():
    """检查运行环境"""
    print("🔍 检查运行环境...")
    
    # 检查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要Python 3.7或更高版本")
        return False
    
    # 检查依赖包
    missing_packages = []
    try:
        import torch
        import cv2
        import numpy as np
        from PIL import Image
        import tqdm
    except ImportError as e:
        missing_packages.append(str(e))
    
    try:
        from realesrgan import RealESRGANer
    except ImportError:
        missing_packages.append("realesrgan")
    
    if missing_packages:
        print("❌ 缺少依赖包:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print("\\n🔧 请运行: python3 setup_env.py 安装依赖")
        return False
    
    # 检查模型文件
    weights_dir = Path("weights")
    if not weights_dir.exists() or not list(weights_dir.glob("*.pth")):
        print("❌ 未找到模型文件")
        print("🔧 请运行: python3 setup_env.py 下载模型")
        return False
    
    print("✅ 环境检查通过")
    return True

def list_available_models():
    """列出可用模型"""
    models = {
        "RealESRGAN_x4plus": "通用4倍超分辨率模型（推荐）",
        "RealESRGAN_x4plus_anime_6B": "动漫图像4倍超分辨率模型", 
        "RealESRGAN_x2plus": "通用2倍超分辨率模型",
        "RealESRNet_x4plus": "更保守的4倍超分辨率模型",
        "realesr-animevideov3": "动画视频超分辨率模型",
        "realesr-general-x4v3": "通用4倍模型v3"
    }
    
    print("📋 可用模型:")
    for model, desc in models.items():
        model_file = f"weights/{model}.pth"
        status = "✅" if Path(model_file).exists() else "❌"
        print(f"   {status} {model}: {desc}")
    
    return models

def enhance_image(input_path, output_path, model_name="RealESRGAN_x4plus", scale=4):
    """
    增强单张图像
    
    Args:
        input_path: 输入图像路径
        output_path: 输出图像路径  
        model_name: 模型名称
        scale: 放大倍数
    """
    try:
        print(f"🎨 处理图像: {input_path}")
        print(f"📝 使用模型: {model_name}")
        print(f"📏 放大倍数: {scale}x")
        
        # 导入必要的模块
        from realesrgan import RealESRGANer
        from basicsr.archs.rrdbnet_arch import RRDBNet
        from realesrgan.archs.srvgg_arch import SRVGGNetCompact
        
        # 设置模型参数
        if model_name == 'RealESRGAN_x4plus':
            model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
            model_path = 'weights/RealESRGAN_x4plus.pth'
        elif model_name == 'RealESRNet_x4plus':
            model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
            model_path = 'weights/RealESRNet_x4plus.pth'
        elif model_name == 'RealESRGAN_x4plus_anime_6B':
            model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=6, num_grow_ch=32, scale=4)
            model_path = 'weights/RealESRGAN_x4plus_anime_6B.pth'
        elif model_name == 'RealESRGAN_x2plus':
            model = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=2)
            model_path = 'weights/RealESRGAN_x2plus.pth'
        elif model_name == 'realesr-animevideov3':
            model = SRVGGNetCompact(num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=16, upscale=4, act_type='prelu')
            model_path = 'weights/realesr-animevideov3.pth'
        elif model_name == 'realesr-general-x4v3':
            model = SRVGGNetCompact(num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=32, upscale=4, act_type='prelu')
            model_path = 'weights/realesr-general-x4v3.pth'
        else:
            raise ValueError(f"不支持的模型: {model_name}")
        
        if not Path(model_path).exists():
            print(f"❌ 模型文件不存在: {model_path}")
            return False
        
        # 创建upsampler
        upsampler = RealESRGANer(
            scale=scale,
            model_path=model_path,
            model=model,
            tile=400,  # 分块大小，显存不足时可以减小
            tile_pad=10,
            pre_pad=0,
            half=False  # 是否使用半精度，可以节省显存
        )
        
        # 读取图像
        import cv2
        img = cv2.imread(str(input_path), cv2.IMREAD_COLOR)
        if img is None:
            print(f"❌ 无法读取图像: {input_path}")
            return False
        
        print(f"📐 原始尺寸: {img.shape[1]}x{img.shape[0]}")
        
        # 执行超分辨率
        print("🚀 开始处理...")
        output, _ = upsampler.enhance(img, outscale=scale)
        
        print(f"📐 输出尺寸: {output.shape[1]}x{output.shape[0]}")
        
        # 保存结果
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(str(output_path), output)
        
        print(f"✅ 处理完成: {output_path}")
        return True
        
    except Exception as e:
        print(f"❌ 处理失败: {e}")
        return False

def batch_enhance(input_dir, output_dir, model_name="RealESRGAN_x4plus", scale=4):
    """
    批量处理图像
    
    Args:
        input_dir: 输入目录
        output_dir: 输出目录
        model_name: 模型名称
        scale: 放大倍数
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    if not input_path.exists():
        print(f"❌ 输入目录不存在: {input_dir}")
        return False
    
    # 查找所有图像文件
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
    image_files = []
    for ext in image_extensions:
        image_files.extend(input_path.glob(f"*{ext}"))
        image_files.extend(input_path.glob(f"*{ext.upper()}"))
    
    if not image_files:
        print(f"❌ 在 {input_dir} 中未找到图像文件")
        return False
    
    print(f"📁 找到 {len(image_files)} 个图像文件")
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 批量处理
    success_count = 0
    for i, img_file in enumerate(image_files, 1):
        print(f"\\n📊 处理进度: {i}/{len(image_files)}")
        
        output_file = output_path / f"{img_file.stem}_enhanced{img_file.suffix}"
        
        if enhance_image(img_file, output_file, model_name, scale):
            success_count += 1
        else:
            print(f"⚠️ 跳过: {img_file.name}")
    
    print(f"\\n🎉 批量处理完成: {success_count}/{len(image_files)} 成功")
    return True

def interactive_mode():
    """交互式模式"""
    print("\\n🎮 进入交互式模式")
    print("你可以选择以下操作:")
    print("  1. 处理单张图像")
    print("  2. 批量处理图像")
    print("  3. 查看可用模型")
    print("  4. 退出")
    
    while True:
        try:
            choice = input("\\n请选择操作 (1-4): ").strip()
            
            if choice == "1":
                # 单张图像处理
                input_file = input("输入图像路径: ").strip()
                if not os.path.exists(input_file):
                    print("❌ 文件不存在")
                    continue
                
                output_file = input("输出图像路径 (按Enter使用默认): ").strip()
                if not output_file:
                    output_file = f"results/{Path(input_file).stem}_enhanced{Path(input_file).suffix}"
                
                models = list_available_models()
                model_name = input("选择模型 (按Enter使用RealESRGAN_x4plus): ").strip()
                if not model_name or model_name not in models:
                    model_name = "RealESRGAN_x4plus"
                
                enhance_image(input_file, output_file, model_name)
                
            elif choice == "2":
                # 批量处理
                input_dir = input("输入图像目录: ").strip()
                if not os.path.exists(input_dir):
                    print("❌ 目录不存在")
                    continue
                
                output_dir = input("输出目录 (按Enter使用results): ").strip()
                if not output_dir:
                    output_dir = "results"
                
                models = list_available_models()
                model_name = input("选择模型 (按Enter使用RealESRGAN_x4plus): ").strip()
                if not model_name or model_name not in models:
                    model_name = "RealESRGAN_x4plus"
                
                batch_enhance(input_dir, output_dir, model_name)
                
            elif choice == "3":
                # 查看模型
                list_available_models()
                
            elif choice == "4":
                print("👋 再见!")
                break
                
            else:
                print("❌ 无效选择，请重试")
                
        except KeyboardInterrupt:
            print("\\n👋 再见!")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="Real-ESRGAN 快速启动工具")
    parser.add_argument('-i', '--input', type=str, help='输入图像或目录')
    parser.add_argument('-o', '--output', type=str, help='输出路径')
    parser.add_argument('-m', '--model', type=str, default='RealESRGAN_x4plus', 
                       help='模型名称 (默认: RealESRGAN_x4plus)')
    parser.add_argument('-s', '--scale', type=int, default=4, help='放大倍数 (默认: 4)')
    parser.add_argument('--interactive', action='store_true', help='交互式模式')
    parser.add_argument('--list-models', action='store_true', help='列出可用模型')
    
    args = parser.parse_args()
    
    print("=== Real-ESRGAN 快速启动 ===\\n")
    
    # 检查环境
    if not check_environment():
        return
    
    # 列出模型
    if args.list_models:
        list_available_models()
        return
    
    # 交互式模式
    if args.interactive:
        interactive_mode()
        return
    
    # 命令行模式
    if not args.input:
        print("❌ 请指定输入路径，或使用 --interactive 进入交互式模式")
        print("💡 使用示例:")
        print("   python3 quick_start.py -i inputs/test.jpg -o results/test_enhanced.jpg")
        print("   python3 quick_start.py -i inputs -o results")
        print("   python3 quick_start.py --interactive")
        return
    
    # 确定输出路径
    if not args.output:
        if os.path.isfile(args.input):
            args.output = f"results/{Path(args.input).stem}_enhanced{Path(args.input).suffix}"
        else:
            args.output = "results"
    
    # 处理图像
    if os.path.isfile(args.input):
        enhance_image(args.input, args.output, args.model, args.scale)
    elif os.path.isdir(args.input):
        batch_enhance(args.input, args.output, args.model, args.scale)
    else:
        print(f"❌ 输入路径无效: {args.input}")

if __name__ == "__main__":
    main()