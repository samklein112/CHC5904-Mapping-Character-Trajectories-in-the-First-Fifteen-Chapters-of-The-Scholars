import requests
from bs4 import BeautifulSoup
import os

def simple_scrape():

    url = "https://ctext.org/rulin-waishi/1"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 尝试多种可能的内容选择器
            content_selectors = [
                'div#content',
                'div.text', 
                'div#content3',
                'div[style*="margin"]'  # 包含margin样式的div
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
                
                # 保存到桌面
                desktop = os.path.join(os.path.expanduser("~"), "Desktop")
                file_path = os.path.join(desktop, "儒林外史_第一回.txt")
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(clean_text)
                
                print(f"成功保存到: {file_path}")
                return clean_text
            else:
                print("无法找到正文内容")
                return None
                
    except Exception as e:
        print(f"错误: {e}")
        return None

# 运行爬虫
if __name__ == "__main__":
    simple_scrape()