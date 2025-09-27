# Book-Sync (书籍同步)

一个将网页上的书籍信息快速同步到您 Notion 数据库的工具。

目前支持：
- 番茄小说 (fanqienovel.com)

## 功能特性

- 从一个 URL 解析书籍信息（书名、作者、简介、封面、状态）。
- 将书籍信息作为一个新页面添加到指定的 Notion 数据库。
- 将书籍封面设置为 Notion 页面的图标。
- 通过 `.env` 文件进行配置。
- 通过命令行参数输入 URL。

## 安装教程

1.  克隆本仓库或下载源代码。
2.  安装所需的 Python 依赖包：
    ```bash
    pip install -r requirements.txt
    ```

## 配置说明

1.  在项目根目录中，通过复制示例文件来创建一个 `.env` 文件：
    ```bash
    copy .env.example .env
    ```
2.  编辑 `.env` 文件，填入您的 Notion API 密钥和数据库 ID。
    -   `NOTION_API_KEY`: 您的 Notion 集成 token。您可以从[这里](https://www.notion.so/my-integrations)获取。
    -   `NOTION_DATABASE_ID`: 您想要保存书籍的 Notion 数据库的 ID。请确保您的集成有权访问此数据库。

## 使用方法

在项目的根目录中运行脚本，并将书籍的 URL 作为参数传入：

```bash
python src/main.py "https://fanqienovel.com/page/书籍ID"
```

使用示例：
```bash
python src/main.py "https://fanqienovel.com/page/7049635833698519583"
```