"""Telegram Bot主程序 - 小红书图片下载器"""
import os
import logging
import tempfile
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from dotenv import load_dotenv
from xiaohongshu_downloader import XiaohongshuDownloader

# 加载环境变量
load_dotenv()

# 配置日志
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# 初始化下载器
downloader = XiaohongshuDownloader()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """处理 /start 命令"""
    welcome_message = """
👋 欢迎使用小红书图片下载器！

📝 使用方法：
直接发送小红书笔记链接给我，我会帮你下载里面的所有原图。

✨ 支持的链接格式：
• https://www.xiaohongshu.com/explore/...
• http://xhslink.com/... (短链接)

💡 提示：
• 一次只处理一个链接
• 下载可能需要几秒钟，请耐心等待
• 如遇到问题，请稍后重试

开始使用吧！发送一个小红书链接试试 😊
"""
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """处理 /help 命令"""
    help_text = """
🔧 帮助信息

命令列表：
/start - 开始使用
/help - 查看帮助

使用步骤：
1. 打开小红书App
2. 找到想要下载的笔记
3. 点击分享按钮，复制链接
4. 发送链接给我
5. 等待下载完成

⚠️ 注意事项：
• 仅用于个人学习和研究
• 请尊重原作者版权
• 不要用于商业用途
"""
    await update.message.reply_text(help_text)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """处理用户消息"""
    message_text = update.message.text

    # 检查是否包含小红书链接
    if not downloader.is_xiaohongshu_url(message_text):
        await update.message.reply_text(
            "❌ 未检测到小红书链接\n\n"
            "请发送有效的小红书链接，例如：\n"
            "https://www.xiaohongshu.com/explore/..."
        )
        return

    # 发送处理中消息
    processing_msg = await update.message.reply_text("🔍 正在解析链接...")

    try:
        # 获取图片URL列表
        image_urls = downloader.get_images(message_text)

        if not image_urls:
            await processing_msg.edit_text(
                "❌ 未能获取到图片\n\n"
                "可能的原因：\n"
                "• 链接无效或已失效\n"
                "• 该笔记不包含图片\n"
                "• 网络问题\n\n"
                "请检查链接后重试"
            )
            return

        await processing_msg.edit_text(
            f"✅ 找到 {len(image_urls)} 张图片\n"
            f"📥 开始下载..."
        )

        # 下载并发送图片
        temp_dir = tempfile.mkdtemp()
        success_count = 0

        for idx, img_url in enumerate(image_urls, 1):
            try:
                # 更新进度
                await processing_msg.edit_text(
                    f"📥 下载中 ({idx}/{len(image_urls)})..."
                )

                # 下载图片
                file_path = os.path.join(temp_dir, f"image_{idx}.jpg")
                if downloader.download_image(img_url, file_path):
                    # 发送图片
                    with open(file_path, 'rb') as photo:
                        await update.message.reply_photo(
                            photo=photo,
                            caption=f"图片 {idx}/{len(image_urls)}"
                        )
                    success_count += 1

                    # 删除临时文件
                    os.remove(file_path)

            except Exception as e:
                logger.error(f"处理图片 {idx} 时出错: {e}")
                continue

        # 清理临时目录
        try:
            os.rmdir(temp_dir)
        except:
            pass

        # 发送完成消息
        if success_count > 0:
            await processing_msg.edit_text(
                f"✅ 下载完成！\n"
                f"成功: {success_count}/{len(image_urls)} 张图片"
            )
        else:
            await processing_msg.edit_text(
                "❌ 下载失败\n"
                "所有图片均未能成功下载，请稍后重试"
            )

    except Exception as e:
        logger.error(f"处理消息时出错: {e}")
        await processing_msg.edit_text(
            f"❌ 处理失败\n\n"
            f"错误信息: {str(e)}\n\n"
            f"请稍后重试或联系管理员"
        )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """处理错误"""
    logger.error(f"Update {update} caused error {context.error}")


def main():
    """启动Bot"""
    # 获取Bot Token
    token = os.getenv('TELEGRAM_BOT_TOKEN')

    if not token:
        logger.error("未找到 TELEGRAM_BOT_TOKEN 环境变量")
        logger.info("请创建 .env 文件并设置: TELEGRAM_BOT_TOKEN=你的bot token")
        return

    # 创建Application
    application = Application.builder().token(token).build()

    # 注册处理器
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # 注册错误处理器
    application.add_error_handler(error_handler)

    # 启动Bot
    logger.info("Bot启动中...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
