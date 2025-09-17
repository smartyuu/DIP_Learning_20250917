#!/bin/bash

# Real-ESRGAN 一键启动脚本
# 自动检测环境并启动项目

echo "==================================="
echo "🚀 Real-ESRGAN 项目启动脚本"
echo "==================================="
echo ""

# 颜色定义
RED='\\033[0;31m'
GREEN='\\033[0;32m'
YELLOW='\\033[1;33m'
BLUE='\\033[0;34m'
NC='\\033[0m' # No Color

# 检查Python版本
echo "🔍 检查Python环境..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
    echo -e "${GREEN}✅ Python版本: $PYTHON_VERSION${NC}"
    
    # 检查版本是否满足要求
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
    
    if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 7 ]); then
        echo -e "${RED}❌ 需要Python 3.7或更高版本${NC}"
        exit 1
    fi
else
    echo -e "${RED}❌ 未找到Python3，请先安装Python${NC}"
    exit 1
fi

# 检查pip
if ! command -v pip3 &> /dev/null; then
    echo -e "${YELLOW}⚠️ pip3未找到，尝试安装...${NC}"
    sudo apt-get update && sudo apt-get install -y python3-pip
fi

# 检查git
if ! command -v git &> /dev/null; then
    echo -e "${YELLOW}⚠️ git未找到，尝试安装...${NC}"
    sudo apt-get update && sudo apt-get install -y git
fi

echo ""
echo "==================================="
echo "📋 可用的启动选项"
echo "==================================="
echo ""
echo "请选择要执行的操作:"
echo ""
echo -e "${BLUE}1.${NC} 🔧 环境配置和依赖安装"
echo -e "${BLUE}2.${NC} 🧪 运行环境测试"
echo -e "${BLUE}3.${NC} 🎮 启动交互式处理工具"
echo -e "${BLUE}4.${NC} 🖼️ 处理示例图像"
echo -e "${BLUE}5.${NC} 📖 查看帮助文档"
echo -e "${BLUE}6.${NC} 🏃 直接运行推理 (跳过配置)"
echo -e "${BLUE}7.${NC} 🚪 退出"
echo ""

while true; do
    echo -n "请输入选项编号 (1-7): "
    read choice
    
    case $choice in
        1)
            echo ""
            echo -e "${YELLOW}🔧 开始环境配置...${NC}"
            echo "这将安装所有依赖包并下载预训练模型"
            echo -n "是否继续? (y/N): "
            read confirm
            if [[ $confirm =~ ^[Yy]$ ]]; then
                python3 setup_env.py
            else
                echo "取消配置"
            fi
            break
            ;;
        2)
            echo ""
            echo -e "${YELLOW}🧪 运行环境测试...${NC}"
            if [ -f "test_realesrgan.py" ]; then
                python3 test_realesrgan.py
            else
                echo -e "${RED}❌ 测试脚本不存在，请先运行环境配置${NC}"
            fi
            break
            ;;
        3)
            echo ""
            echo -e "${YELLOW}🎮 启动交互式工具...${NC}"
            if [ -f "quick_start.py" ]; then
                python3 quick_start.py --interactive
            else
                echo -e "${RED}❌ 快速启动脚本不存在${NC}"
            fi
            break
            ;;
        4)
            echo ""
            echo -e "${YELLOW}🖼️ 处理示例图像...${NC}"
            
            # 检查inputs目录
            if [ ! -d "inputs" ]; then
                echo -e "${RED}❌ inputs目录不存在${NC}"
                break
            fi
            
            # 找到第一个图像文件
            SAMPLE_IMAGE=$(find inputs/ -name "*.jpg" -o -name "*.png" | head -1)
            
            if [ -z "$SAMPLE_IMAGE" ]; then
                echo -e "${RED}❌ inputs目录中没有找到图像文件${NC}"
                break
            fi
            
            echo "找到示例图像: $SAMPLE_IMAGE"
            echo "正在处理..."
            
            mkdir -p results
            
            if [ -f "quick_start.py" ]; then
                python3 quick_start.py -i "$SAMPLE_IMAGE" -o "results/$(basename "$SAMPLE_IMAGE" | sed 's/\\(.*\\)\\./\\1_enhanced./')jpg"
            else
                python3 inference_realesrgan.py -i "$SAMPLE_IMAGE" -o results/
            fi
            break
            ;;
        5)
            echo ""
            echo -e "${YELLOW}📖 打开帮助文档...${NC}"
            if [ -f "启动指南.md" ]; then
                if command -v less &> /dev/null; then
                    less "启动指南.md"
                elif command -v more &> /dev/null; then
                    more "启动指南.md"
                else
                    cat "启动指南.md"
                fi
            else
                echo "帮助文档："
                echo ""
                echo "基本使用："
                echo "  python3 quick_start.py --interactive"
                echo "  python3 inference_realesrgan.py -i inputs -o results"
                echo ""
                echo "查看所有选项："
                echo "  python3 inference_realesrgan.py --help"
            fi
            break
            ;;
        6)
            echo ""
            echo -e "${YELLOW}🏃 直接运行推理...${NC}"
            echo "使用默认参数处理inputs目录中的图像"
            
            if [ ! -d "inputs" ]; then
                echo -e "${RED}❌ inputs目录不存在${NC}"
                break
            fi
            
            mkdir -p results
            python3 inference_realesrgan.py -i inputs -o results
            break
            ;;
        7)
            echo ""
            echo -e "${GREEN}👋 再见!${NC}"
            exit 0
            ;;
        *)
            echo -e "${RED}❌ 无效选择，请输入1-7${NC}"
            ;;
    esac
done

echo ""
echo "==================================="
echo -e "${GREEN}✅ 操作完成${NC}"
echo "==================================="
echo ""
echo "📁 结果文件通常保存在 results/ 目录中"
echo "📖 更多信息请查看 启动指南.md"
echo ""
echo "💡 常用命令:"
echo "   python3 quick_start.py --interactive  # 交互式模式"
echo "   python3 quick_start.py -i image.jpg -o enhanced.jpg  # 处理单张图像"
echo "   python3 inference_realesrgan.py -i inputs -o results  # 批量处理"
echo ""