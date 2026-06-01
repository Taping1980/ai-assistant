#!/bin/bash

echo "================================"
echo "AI智能助手启动脚本"
echo "================================"
echo ""

if [ ! -f ".env" ]; then
    echo "⚠️  配置文件 .env 不存在，正在创建..."
    cp .env.example .env
    echo "✅ 已创建 .env 文件"
    echo ""
    echo "请编辑 .env 文件，填入你的API密钥："
    echo "  - DASHSCOPE_API_KEY (通义千问)"
    echo "  - OPENAI_API_KEY (GPT)"
    echo "  - ANTHROPIC_API_KEY (Claude)"
    echo ""
    read -p "按回车键继续..."
fi

echo "📦 检查依赖..."
pip install -q Flask flask-cors requests python-dotenv 2>/dev/null

echo ""
echo "🚀 启动AI智能助手..."
echo "   访问地址: http://localhost:5000"
echo "   按 Ctrl+C 停止"
echo ""

python app.py
