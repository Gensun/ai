# MySQL MCP Server

这是一个基于 Model Context Protocol (MCP) 的 MySQL 数据库交互服务。它允许 LLM (如 Claude, Cursor) 通过 MCP 协议直接查询和分析 MySQL 数据库。

## 功能列表

- **list_tables**: 列出数据库中的所有表
- **describe_table**: 查看指定表的结构信息
- **explain_sql**: 分析 SQL 语句的执行计划
- **run_sql**: 执行 SELECT 查询语句 (为了安全仅支持查询)

## 使用流程

### 1. 环境准备

确保你的系统已安装 Python (建议 3.10+)。

安装项目依赖：

```bash
pip install fastmcp pymysql
```

### 2. 配置数据库连接

服务通过环境变量读取数据库配置。你可以直接在命令行设置，或者在 MCP 客户端配置中设置。

| 环境变量 | 说明 | 默认值 |
|----------|------|--------|
| `MYSQL_HOST` | 数据库主机地址 | localhost |
| `MYSQL_PORT` | 数据库端口 | 3306 |
| `MYSQL_USER` | 数据库用户名 | test |
| `MYSQL_PASSWORD` | 数据库密码 | (空) |
| `MYSQL_DATABASE` | 目标数据库名 | (空) |

### 3. 运行与测试

你可以使用 MCP Inspector 来测试服务是否正常工作：

```bash
# 安装 inspector (需要 Node.js)
npm install -g @modelcontextprotocol/inspector

# 运行调试 (记得替换实际的数据库配置)
MYSQL_USER=root MYSQL_PASSWORD=secret MYSQL_DATABASE=mydb \
npx @modelcontextprotocol/inspector python mysql_mcp_server.py
```

### 4. 集成到 Claude Desktop

要让 Claude Desktop 使用此工具，请编辑配置文件：
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

添加以下配置：

```json
{
  "mcpServers": {
    "mysql": {
      "command": "python",
      "args": ["/绝对路径/到/你的/mysql_mcp_server.py"],
      "env": {
        "MYSQL_HOST": "localhost",
        "MYSQL_PORT": "3306",
        "MYSQL_USER": "your_username",
        "MYSQL_PASSWORD": "your_password",
        "MYSQL_DATABASE": "your_database"
      }
    }
  }
}
```

保存后重启 Claude Desktop，你就可以在对话中让 Claude 查询数据库了。

### 5. 集成到 Cursor

在 Cursor 中配置 MCP Server：
1. 打开 Cursor Settings > Features > MCP
2. 点击 "Add New MCP Server"
3. Name: `mysql` (或任意名称)
4. Type: `stdio`
5. Command: `python /绝对路径/到/你的/mysql_mcp_server.py`
6. 在 Environment Variables 中添加上述数据库配置。
