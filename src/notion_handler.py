import os
from notion_client import Client

def get_property_map(db_properties):
    """
    分析数据库属性并创建字段映射。
    """
    prop_map = {}
    # 定义每个字段的候选名称（小写）
    candidates = {
        'author': ['author', '作者'],
        'description': ['description', '简介', 'summary'],
        'status': ['status', '状态'],
        'url': ['url', '链接', 'link'],
        'cover_file': ['cover', '封面', 'image', '图片'] # 新增：用于文件属性
    }

    for name, prop in db_properties.items():
        prop_type = prop['type']
        name_lower = name.lower()

        if prop_type == 'title':
            prop_map['title'] = name
        elif prop_type == 'rich_text':
            if not prop_map.get('author') and name_lower in candidates['author']:
                prop_map['author'] = name
            elif not prop_map.get('description') and name_lower in candidates['description']:
                prop_map['description'] = name
        elif prop_type == 'select' and name_lower in candidates['status']:
            prop_map['status'] = name
        elif prop_type == 'url' and name_lower in candidates['url']:
            prop_map['url'] = name
        elif prop_type == 'files' and name_lower in candidates['cover_file']:
            prop_map['cover_file'] = name # 新增：匹配文件属性
            
    return prop_map

def add_book_to_notion(book_info):
    """
    将一本书添加到 Notion 数据库，并自动匹配属性。
    """
    notion_token = os.getenv("NOTION_API_KEY")
    database_id = os.getenv("NOTION_DATABASE_ID")

    if not notion_token or not database_id:
        print("错误：.env 文件中未设置 NOTION_API_KEY 或 NOTION_DATABASE_ID。")
        return False

    notion = Client(auth=notion_token)

    try:
        db_info = notion.databases.retrieve(database_id=database_id)
        db_properties = db_info['properties']
        prop_map = get_property_map(db_properties)
        
        required_keys = ['title', 'author', 'description', 'status', 'url']
        missing_keys = [key for key in required_keys if key not in prop_map]
        if missing_keys:
            print("错误：在您的 Notion 数据库中未能找到所有必需的字段。")
            print(f"缺失的字段: {missing_keys}")
            print("请检查您的数据库是否包含以下建议的字段名和类型：")
            print("- 书名 (标题类型), 作者 (富文本类型), 简介 (富文本类型), 状态 (单选类型), 链接 (URL类型)")
            return False

        new_page_properties = {
            prop_map['title']: {'title': [{'text': {'content': book_info['title']}}]},
            prop_map['author']: {'rich_text': [{'text': {'content': book_info['author']}}]},
            prop_map['description']: {'rich_text': [{'text': {'content': book_info['description'][:2000]}}]}, 
            prop_map['status']: {'select': {'name': book_info['status']}},
            prop_map['url']: {'url': book_info['url']}
        }

        # 新增：如果找到了封面文件属性，并且有封面URL，则添加它
        if prop_map.get('cover_file') and book_info.get('cover_url'):
            new_page_properties[prop_map['cover_file']] = {
                'files': [
                    {
                        'type': 'external',
                        'name': 'cover.jpg',
                        'external': {
                            'url': book_info['cover_url']
                        }
                    }
                ]
            }

        notion.pages.create(
            parent={"database_id": database_id},
            properties=new_page_properties,
            icon=None # 不再设置图标或封面，以避免错误
        )
        print(f"成功将 '{book_info['title']}' 添加到 Notion。")
        return True

    except Exception as e:
        print(f"将页面添加到 Notion 时出错: {e}")
        return False
