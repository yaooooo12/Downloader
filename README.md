# 小红书图片下载 Telegram Bot

一个简单的 Telegram Bot，用于下载小红书笔记中的原图。

## 功能特性

- 📥 自动下载小红书笔记中的所有图片
- 🖼️ 获取原图质量
- ⚡ 支持短链接自动解析
- 🤖 简单易用的 Telegram 交互界面

## 支持的链接格式

- `https://www.xiaohongshu.com/explore/...`
- `http://xhslink.com/...` (短链接)

## 安装说明

### 1. 克隆项目

```bash
git clone <repository-url>
cd Downloader
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

或使用虚拟环境：

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

### 3. 配置 Bot Token

1. 在 Telegram 中找到 [@BotFather](https://t.me/BotFather)
2. 发送 `/newbot` 创建新的 Bot（或使用现有 Bot）
3. 获取 Bot Token

4. 创建 `.env` 文件：

```bash
cp .env.example .env
```

5. 编辑 `.env` 文件，填入你的 Bot Token：

```
TELEGRAM_BOT_TOKEN=你的bot_token
```

### 4. 运行 Bot

```bash
python bot.py
```

## 使用方法

1. 在 Telegram 中找到你的 Bot
2. 发送 `/start` 开始使用
3. 直接发送小红书链接
4. 等待 Bot 下载并发送图片

## 命令列表

- `/start` - 开始使用，查看欢迎信息
- `/help` - 查看帮助信息

## 项目结构

```
Downloader/
├── bot.py                      # Telegram Bot 主程序
├── xiaohongshu_downloader.py   # 小红书下载器模块
├── requirements.txt            # Python 依赖
├── .env                        # 环境变量配置（需自行创建）
├── .env.example               # 环境变量配置模板
├── .gitignore                 # Git 忽略配置
└── README.md                  # 项目说明
```

## 技术栈

- **Python 3.7+**
- **python-telegram-bot**: Telegram Bot API 库
- **requests**: HTTP 请求库
- **beautifulsoup4**: HTML 解析库
- **python-dotenv**: 环境变量管理

## 注意事项

⚠️ **免责声明**

- 本项目仅供学习和研究使用
- 请尊重原创作者的版权
- 不要将下载的内容用于商业用途
- 使用本工具产生的任何法律问题，由使用者自行承担

⚠️ **使用限制**

- 小红书可能会更新反爬虫策略，导致功能失效
- 请适度使用，避免频繁请求
- 建议添加请求间隔，避免被封禁

## 常见问题

### Q: Bot 无法获取图片怎么办？

A: 可能的原因：
- 链接已失效
- 该笔记不包含图片
- 小红书更新了页面结构
- 网络问题

### Q: 下载的图片质量如何？

A: Bot 会尽量获取原图质量的图片。

### Q: 支持视频下载吗？

A: 目前仅支持图片下载，不支持视频。

## 开发计划

- [ ] 支持视频下载
- [ ] 添加批量下载功能
- [ ] 优化下载速度
- [ ] 添加更多错误处理
- [ ] 支持更多平台

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue。
