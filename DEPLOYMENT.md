# 🚀 AI智能助手 - Railway云平台部署指南

## 📋 部署概览

本指南将帮助你把AI智能助手部署到 **Railway云平台**，让手机和电脑都能访问！

### ⭐ 为什么选择Railway？

- ✅ **免费额度**: 500小时/月（足够个人使用）
- ✅ **自动生成公网URL**: 部署后立即可用
- ✅ **无需配置服务器**: 一键部署
- ✅ **支持Python**: 原生支持Flask应用

---

## 📝 部署步骤

### 第一步：准备GitHub仓库

1. **创建GitHub账号** (如果没有)
   - 访问 https://github.com
   - 点击 "Sign up" 注册

2. **创建新仓库**
   - 点击右上角 "+" → "New repository"
   - 仓库名称：`ai-assistant`
   - 选择 "Private" 或 "Public"
   - 点击 "Create repository"

3. **推送代码到GitHub**
   在终端执行（GitHub会给出具体命令）：
   ```bash
   git remote add origin https://github.com/你的用户名/ai-assistant.git
   git push -u origin master
   ```

### 第二步：部署到Railway

1. **注册Railway账号**
   - 访问 https://railway.app
   - 使用 GitHub 账号登录（推荐）
   - 点击 "Login with GitHub"

2. **创建新项目**
   - 点击 "New Project" 按钮
   - 选择 "Deploy from GitHub repo"
   - 授权 Railway 访问你的 GitHub
   - 选择 `ai-assistant` 仓库

3. **Railway自动检测**
   - Railway会自动检测到Python应用
   - 它会读取 `railway.json` 配置文件
   - 点击 "Deploy Now" 开始部署

4. **等待部署完成** ⏱️
   - 通常需要 2-5 分钟
   - 可以看到实时日志
   - 部署成功会显示绿色 ✓

### 第三步：配置API密钥

部署完成后需要配置AI模型的API密钥：

1. **在Railway项目中添加环境变量**
   - 点击你的项目
   - 进入 "Settings" 标签
   - 找到 "Environment Variables"
   - 添加以下变量（至少选择一个）：

   **方案A：通义千问（推荐国内用户）**
   ```
   Variable Name: DASHSCOPE_API_KEY
   Variable Value: sk-xxxxxxxxxxxxxxxx  (你的通义千问API Key)
   ```

   **方案B：OpenAI GPT**
   ```
   Variable Name: OPENAI_API_KEY
   Variable Value: sk-xxxxxxxxxxxxxxxx  (你的OpenAI API Key)
   ```

   **方案C：Claude**
   ```
   Variable Name: ANTHROPIC_API_KEY
   Variable Value: sk-ant-xxxxxxxx  (你的Claude API Key)
   ```

2. **重启应用**
   - Railway会自动检测环境变量变化
   - 如果没有自动重启，点击 "Redeploy"

### 第四步：访问你的AI助手 🎉

部署成功！Railway会提供一个公网URL，例如：
```
https://ai-assistant.up.railway.app
```

用手机或电脑访问这个链接即可！

---

## 🔧 获取API密钥

### 通义千问（推荐）

1. 访问 https://dashscope.console.aliyun.com
2. 注册/登录阿里云账号
3. 开通 "百炼" 服务
4. 进入控制台 → API-KEY管理
5. 创建新的API-KEY并复制

### OpenAI GPT

1. 访问 https://platform.openai.com
2. 注册账号并绑定信用卡
3. 进入 API → API Keys
4. 创建新的API Key并复制

### Anthropic Claude

1. 访问 https://www.anthropic.com
2. 注册并登录
3. 进入 Console → API Keys
4. 创建新的API Key并复制

---

## 💡 使用技巧

### 📱 手机端使用

1. **推荐浏览器**: Chrome / Safari
2. **首次使用**: 允许麦克风权限
3. **语音识别**: 点击麦克风按钮说话
4. **语音播报**: 开启后AI回复会自动朗读

### 🔄 切换AI模型

在界面右上角的模型选择器中可以切换：
- 通义千问（国内首选）
- GPT-4（需要代理）
- Claude（长文本更强）
- 本地模型（需自行部署）

### 🧠 记忆功能

- 所有对话自动保存在云端数据库
- 记忆面板可以查看历史信息
- 支持多会话管理

---

## ❓ 常见问题

### Q: 部署失败了怎么办？

**A:**
1. 查看Railway日志定位问题
2. 常见问题：
   - Python版本不兼容 → 检查 requirements.txt
   - 缺少依赖 → 检查 requirements.txt 是否完整
   - API Key错误 → 重新配置环境变量

### Q: 访问很慢怎么办？

**A:**
1. 检查网络连接
2. Railway免费版服务器在国外，国内访问可能较慢
3. 考虑使用国内云平台（如阿里云、腾讯云）

### Q: 如何更新代码？

**A:**
1. 修改本地代码
2. 提交到GitHub
   ```bash
   git add .
   git commit -m "更新内容"
   git push
   ```
3. Railway会自动检测并重新部署

### Q: 免费额度用完了怎么办？

**A:**
1. Railway免费额度：500小时/月
2. 如果用完，可以：
   - 升级到付费版（$5/月起）
   - 等待下个月额度重置
   - 使用其他免费平台（Render、Vercel等）

---

## 🎯 项目特性回顾

✅ **语音识别** - 浏览器原生Web Speech API  
✅ **文字转语音** - 自动朗读AI回复  
✅ **多AI模型** - 通义千问/GPT/Claude  
✅ **视觉能力** - 图片上传与分析  
✅ **记忆系统** - 自动保存对话历史  
✅ **响应式设计** - 手机/电脑完美适配  
✅ **本地存储** - 数据不上传第三方  

---

## 📞 需要帮助？

如果部署过程中遇到问题：
1. 查看Railway官方文档：https://docs.railway.app
2. 查看项目GitHub Issues
3. 检查API Key是否正确配置

祝部署成功！🎉
