import requests
from bs4 import BeautifulSoup

def parse_fanqie_url(url):
    """
    解析番茄小说 URL 以提取书籍信息。

    Args:
        url (str): 书籍页面的 URL。

    Returns:
        dict: 包含书籍信息的字典，如果解析失败则返回 None。
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # 根据用户提供的信息更新选择器 (2025-09-27)
        title = soup.find('h1').text.strip()
        author = soup.find('span', class_='author-name-text').text.strip()
        description = soup.find('div', class_='page-abstract-content').text.strip()
        cover_url = soup.find('img', class_='book-cover-img')['src']
        
        # 清理URL，移除签名的查询参数，解决 Notion API 不接受动态链接的问题
        cleaned_cover_url = cover_url.split('?')[0]

        # 状态直接取第一个标签的文本
        status = soup.find('div', class_='info-label').find('span').text.strip()

        return {
            'title': title,
            'author': author,
            'description': description,
            'cover_url': cleaned_cover_url, # 使用清理后的URL
            'status': status,
            'url': url
        }

    except requests.RequestException as e:
        print(f"获取 URL 时出错: {e}")
        return None
    except (AttributeError, TypeError) as e:
        print(f"解析 HTML 时出错。网站结构可能已更改或提供的信息不完整。错误: {e}")
        return None

if __name__ == '__main__':
    # 用于测试
    # 你可以用一个有效的番茄小说 URL 替换此 URL 来测试解析器。
    test_url = "https://fanqienovel.com/page/7366084874194652222"
    book_info = parse_fanqie_url(test_url)
    if book_info:
        print(book_info)