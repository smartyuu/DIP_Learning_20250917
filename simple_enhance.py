#!/usr/bin/env python3
"""
简单的图像增强脚本，绕过兼容性问题
"""

import os
import cv2
import numpy as np
import torch
from pathlib import Path

def simple_upscale(input_path, output_path, scale=4):
    """
    使用简单的双线性插值进行图像放大
    """
    print(f"🎨 处理图像: {input_path}")
    
    # 读取图像
    img = cv2.imread(str(input_path))
    if img is None:
        print(f"❌ 无法读取图像: {input_path}")
        return False
    
    h, w = img.shape[:2]
    print(f"📐 原始尺寸: {w}x{h}")
    
    # 简单放大 (双线性插值)
    new_h, new_w = h * scale, w * scale
    enlarged = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_CUBIC)
    
    print(f"📐 输出尺寸: {new_w}x{new_h}")
    
    # 保存结果
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(str(output_path), enlarged)
    
    print(f"✅ 处理完成: {output_path}")
    return True

def main():
    print("=== 简单图像放大工具 ===\n")
    
    # 检查输入目录
    input_dir = Path("inputs")
    if not input_dir.exists():
        print("❌ inputs目录不存在")
        return
    
    # 创建输出目录
    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)
    
    # 查找图像文件
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
    image_files = []
    for ext in image_extensions:
        image_files.extend(input_dir.glob(f"*{ext}"))
        image_files.extend(input_dir.glob(f"*{ext.upper()}"))
    
    if not image_files:
        print("❌ 在inputs目录中未找到图像文件")
        return
    
    print(f"📁 找到 {len(image_files)} 个图像文件")
    
    # 处理每个图像
    success_count = 0
    for i, img_file in enumerate(image_files, 1):
        print(f"\n📊 处理进度: {i}/{len(image_files)}")
        
        output_file = output_dir / f"{img_file.stem}_4x{img_file.suffix}"
        
        if simple_upscale(img_file, output_file, scale=4):
            success_count += 1
        else:
            print(f"⚠️ 跳过: {img_file.name}")
    
    print(f"\n🎉 处理完成: {success_count}/{len(image_files)} 成功")
    print(f"📁 结果保存在: {output_dir}")

if __name__ == "__main__":
    main()