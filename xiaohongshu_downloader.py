"""小红书图片下载器模块"""
import re
import requests
from bs4 import BeautifulSoup
from typing import List, Optional
import json


class XiaohongshuDownloader:
    """小红书内容下载器"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'https://www.xiaohongshu.com/',
        }

    def is_xiaohongshu_url(self, url: str) -> bool:
        """检查是否为小红书链接"""
        patterns = [
            r'xiaohongshu\.com',
            r'xhslink\.com',
        ]
        return any(re.search(pattern, url) for pattern in patterns)

    def extract_note_id(self, url: str) -> Optional[str]:
        """从URL中提取笔记ID"""
        # 处理短链接，需要先获取真实URL
        if 'xhslink.com' in url:
            try:
                response = requests.get(url, headers=self.headers, allow_redirects=True, timeout=10)
                url = response.url
            except Exception as e:
                print(f"解析短链接失败: {e}")
                return None

        # 提取笔记ID
        match = re.search(r'/explore/([a-zA-Z0-9]+)', url)
        if match:
            return match.group(1)

        match = re.search(r'/discovery/item/([a-zA-Z0-9]+)', url)
        if match:
            return match.group(1)

        return None

    def get_images(self, url: str) -> List[str]:
        """
        从小红书链接获取所有图片URL

        Args:
            url: 小红书链接

        Returns:
            图片URL列表
        """
        if not self.is_xiaohongshu_url(url):
            return []

        note_id = self.extract_note_id(url)
        if not note_id:
            print("无法提取笔记ID")
            return []

        try:
            # 构建完整URL
            full_url = f"https://www.xiaohongshu.com/explore/{note_id}"

            # 获取页面内容
            response = requests.get(full_url, headers=self.headers, timeout=15)
            response.raise_for_status()

            # 解析页面
            soup = BeautifulSoup(response.text, 'lxml')

            # 方法1: 从script标签中提取数据
            images = self._extract_from_scripts(soup)

            # 方法2: 如果方法1失败，尝试从img标签提取
            if not images:
                images = self._extract_from_img_tags(soup)

            return images

        except Exception as e:
            print(f"获取图片失败: {e}")
            return []

    def _extract_from_scripts(self, soup: BeautifulSoup) -> List[str]:
        """从script标签中提取图片URL"""
        images = []

        # 查找包含图片数据的script标签
        scripts = soup.find_all('script')
        for script in scripts:
            if script.string and 'imageList' in script.string:
                try:
                    # 尝试提取JSON数据
                    text = script.string

                    # 查找所有可能的图片URL
                    url_patterns = [
                        r'https://[^"\']+\.jpg',
                        r'https://[^"\']+\.png',
                        r'https://[^"\']+\.webp',
                    ]

                    for pattern in url_patterns:
                        found_urls = re.findall(pattern, text)
                        for img_url in found_urls:
                            # 过滤掉缩略图，只保留原图
                            if 'avatar' not in img_url and img_url not in images:
                                images.append(img_url)

                except Exception as e:
                    print(f"解析script标签失败: {e}")
                    continue

        return images

    def _extract_from_img_tags(self, soup: BeautifulSoup) -> List[str]:
        """从img标签中提取图片URL"""
        images = []

        img_tags = soup.find_all('img')
        for img in img_tags:
            src = img.get('src') or img.get('data-src')
            if src and ('sns-img' in src or 'ci.xiaohongshu.com' in src):
                # 尝试获取原图URL
                original_url = src.split('?')[0]  # 移除查询参数
                if original_url not in images:
                    images.append(original_url)

        return images

    def download_image(self, image_url: str, save_path: str) -> bool:
        """
        下载单张图片

        Args:
            image_url: 图片URL
            save_path: 保存路径

        Returns:
            是否下载成功
        """
        try:
            response = requests.get(image_url, headers=self.headers, timeout=30)
            response.raise_for_status()

            with open(save_path, 'wb') as f:
                f.write(response.content)

            return True

        except Exception as e:
            print(f"下载图片失败 {image_url}: {e}")
            return False
