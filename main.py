import os
from dotenv import load_dotenv
from urllib.parse import urlparse

from src.fanqie_parser import parse_fanqie_url
from src.notion_handler import add_book_to_notion

def is_valid_fanqie_url(url):
    """
    验证 URL 是否是有效的番茄小说 URL。
    """
    try:
        parsed_url = urlparse(url)
        return parsed_url.scheme in ['http', 'https'] and \
               parsed_url.netloc == 'fanqienovel.com' and \
               parsed_url.path.startswith('/page/')
    except (TypeError, AttributeError):
        return False

def main():
    """
    运行脚本的主函数。
    """
    load_dotenv()
    print("--- 书籍信息同步工具已启动 ---")
    print("请粘贴番茄小说书籍的网址，或输入 'exit' 退出。")

    while True:
        book_url = input("\n请输入网址: ")

        if book_url.lower() in ['exit', 'quit', '退出', '']:
            print("感谢使用，程序已退出。")
            break

        if not is_valid_fanqie_url(book_url):
            print("错误：无效的 URL。请输入一个有效的番茄小说书籍页面 URL (例如: https://fanqienovel.com/page/...)。")
            continue

        print("正在解析书籍信息...")
        book_info = parse_fanqie_url(book_url)

        if book_info:
            print("正在将书籍添加到 Notion...")
            add_book_to_notion(book_info)
        else:
            print("未能从该 URL 获取书籍信息，请检查链接或网络。")

if __name__ == "__main__":
    main()