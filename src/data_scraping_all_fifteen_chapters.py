import requests
from bs4 import BeautifulSoup
import time
from pathlib import Path

def scrape_rulin_waishi_chapter(chapter_num):
    """
    爬取《儒林外史》指定章节的正文文本
    
    参数:
    chapter_num: 章节数字 (1-15)
    """
    
    # 数字到中文的映射
    num_to_chinese = {
        1: '一', 2: '二', 3: '三', 4: '四', 5: '五',
        6: '六', 7: '七', 8: '八', 9: '九', 10: '十',
        11: '十一', 12: '十二', 13: '十三', 14: '十四', 15: '十五'
    }
    
    url = f"https://ctext.org/rulin-waishi/{chapter_num}"
    chinese_num = num_to_chinese[chapter_num]
    
    # 设置请求头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        print(f"正在爬取第{chinese_num}回...")
        
        # 发送HTTP请求
        response = requests.get(url, headers=headers)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 尝试多种可能的内容选择器
            content_selectors = [
                'div#content',
                'div.text',
                'div#content3',
                'div[style*="margin"]'
            ]
            
            content_div = None
            for selector in content_selectors:
                content_div = soup.select_one(selector)
                if content_div:
                    break
            
            if content_div:
                # 获取所有文本内容
                text = content_div.get_text().strip()
                
                # 清理文本（移除多余的空行）
                lines = [line.strip() for line in text.split('\n') if line.strip()]
                clean_text = '\n\n'.join(lines)
                
                # 设置保存路径
                desktop = Path.home() / 'Desktop'
                folder_path = desktop / '儒林外史_前15回'
                folder_path.mkdir(exist_ok=True)  # 创建文件夹，如果不存在的话
                
                # 文件命名
                file_name = f"儒林外史_第{chinese_num}回.txt"
                file_path = folder_path / file_name
                
                # 保存到文件
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(clean_text)
                
                print(f"✓ 第{chinese_num}回 爬取成功，保存为: {file_name}")
                print(f"  文本长度: {len(clean_text)} 字符")
                
                return True, len(clean_text)
            else:
                print(f"✗ 第{chinese_num}回 未找到正文内容")
                return False, 0
                
        else:
            print(f"✗ 第{chinese_num}回 请求失败，状态码: {response.status_code}")
            return False, 0
            
    except Exception as e:
        print(f"✗ 第{chinese_num}回 爬取过程中出现错误: {e}")
        return False, 0

def batch_scrape_rulin_waishi(start_chapter=1, end_chapter=20, delay=2):
    """
    批量爬取《儒林外史》多个章节
    
    参数:
    start_chapter: 起始章节 (默认1)
    end_chapter: 结束章节 (默认20)
    delay: 请求间隔时间(秒)，避免对服务器造成压力
    """
    
    print(f"开始批量爬取《儒林外史》第{start_chapter}回到第{end_chapter}回...")
    print("=" * 50)
    
    success_count = 0
    total_chars = 0
    failed_chapters = []
    
    for chapter_num in range(start_chapter, end_chapter + 1):
        success, char_count = scrape_rulin_waishi_chapter(chapter_num)
        
        if success:
            success_count += 1
            total_chars += char_count
        else:
            failed_chapters.append(chapter_num)
        
        # 添加延迟，避免请求过于频繁
        if chapter_num < end_chapter:
            print(f"等待{delay}秒...")
            time.sleep(delay)
    
    # 输出总结报告
    print("\n" + "=" * 50)
    print("爬取完成！总结报告:")
    print(f"成功爬取: {success_count}/{end_chapter - start_chapter + 1} 回")
    print(f"总字符数: {total_chars}")
    
    if failed_chapters:
        print(f"失败的章节: {failed_chapters}")
    else:
        print("所有章节均成功爬取！")
    
    # 显示保存位置
    desktop = Path.home() / 'Desktop'
    folder_path = desktop / '儒林外史_前15回'
    print(f"文件保存位置: {folder_path}")

# 运行批量爬取
if __name__ == "__main__":
    batch_scrape_rulin_waishi(1, 15)
    