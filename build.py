#!/usr/bin/env python3
import os

def cheat_item(cmd, desc, copy_text, keywords=""):
    if not keywords:
        keywords = cmd.lower() + " " + desc.lower()
    return f'''          <div class="cheat-item" data-keywords="{keywords}"><span class="cmd">{cmd}</span><span class="desc">{desc}</span><button class="copy-btn" aria-label="复制" data-copy="{copy_text}"><svg width="14" height="14" viewBox="0 0 24 24" fill="none"><rect x="9" y="9" width="13" height="13" rx="2" stroke="currentColor" stroke-width="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1" stroke="currentColor" stroke-width="2"/></svg></button></div>'''

def section(name, category, items):
    lines = [f'''      <section class="cheatsheet-card" data-category="{category}">
        <div class="card-header"><h2>{name}</h2></div>
        <div class="card-body">''']
    for cmd, desc, copy_text in items:
        lines.append(cheat_item(cmd, desc, copy_text))
    lines.append('''        </div>
      </section>''')
    return '\n'.join(lines)

# Data
git_items = [
    ("git init", "初始化新仓库", "git init"),
    ("git clone <url>", "克隆远程仓库", "git clone <url>"),
    ("git status", "查看工作区状态", "git status"),
    ("git add <file>", "暂存文件到索引", "git add <file>"),
    ('git commit -m "<msg>"', "提交暂存文件", 'git commit -m "<msg>"'),
    ("git push", "推送到远程仓库", "git push"),
    ("git pull", "拉取并合并远程变更", "git pull"),
    ("git fetch", "获取远程更新（不合并）", "git fetch"),
    ("git checkout <branch>", "切换到指定分支", "git checkout <branch>"),
    ("git branch", "列出所有本地分支", "git branch"),
    ("git merge <branch>", "合并指定分支到当前分支", "git merge <branch>"),
    ("git log", "查看提交历史", "git log"),
    ("git reset --hard <commit>", "强制回退到指定提交", "git reset --hard <commit>"),
    ("git stash", "暂存当前工作区更改", "git stash"),
    ("git diff", "查看未暂存的更改", "git diff"),
]

sql_items = [
    ("SELECT", "查询字段", "SELECT"),
    ("FROM", "指定查询表", "FROM"),
    ("WHERE", "条件过滤", "WHERE"),
    ("ORDER BY", "结果排序", "ORDER BY"),
    ("GROUP BY", "字段分组", "GROUP BY"),
    ("HAVING", "分组后过滤", "HAVING"),
    ("JOIN / INNER / LEFT / RIGHT", "表连接", "JOIN"),
    ("UNION", "合并多个查询结果", "UNION"),
    ("INSERT INTO", "插入新记录", "INSERT INTO"),
    ("UPDATE", "更新记录", "UPDATE"),
    ("DELETE FROM", "删除记录", "DELETE FROM"),
    ("CREATE TABLE", "创建新表", "CREATE TABLE"),
    ("ALTER TABLE", "修改表结构", "ALTER TABLE"),
    ("DROP TABLE", "删除表", "DROP TABLE"),
    ("CREATE INDEX", "创建索引", "CREATE INDEX"),
    ("DISTINCT", "去重查询", "DISTINCT"),
    ("COUNT()", "统计数量", "COUNT()"),
    ("SUM()", "求和", "SUM()"),
    ("AVG()", "求平均值", "AVG()"),
    ("MAX()", "最大值", "MAX()"),
    ("MIN()", "最小值", "MIN()"),
]

regex_items = [
    (".", "任意单个字符", "."),
    ("\\d", "任意数字 [0-9]", "\\d"),
    ("\\w", "任意单词字符 [a-zA-Z0-9_]", "\\w"),
    ("\\s", "任意空白字符", "\\s"),
    ("^", "字符串开始", "^"),
    ("$", "字符串结束", "$"),
    ("*", "零次或多次", "*"),
    ("+", "一次或多次", "+"),
    ("?", "零次或一次", "?"),
    ("{n}", "恰好n次", "{n}"),
    ("{n,m}", "n到m次", "{n,m}"),
    ("()", "捕获分组", "()"),
    ("[]", "字符类", "[]"),
    ("[^]", "否定字符类", "[^]"),
    ("|", "逻辑或", "|"),
    ("\\b", "单词边界", "\\b"),
    ("\\", "转义特殊字符", "\\"),
]

redis_items = [
    ("SET", "设置键值对", "SET"),
    ("GET", "获取值", "GET"),
    ("DEL", "删除键", "DEL"),
    ("EXISTS", "检查键是否存在", "EXISTS"),
    ("EXPIRE", "设置过期时间（秒）", "EXPIRE"),
    ("TTL", "获取剩余生存时间", "TTL"),
    ("INCR", "数值递增", "INCR"),
    ("DECR", "数值递减", "DECR"),
    ("HSET", "设置哈希字段", "HSET"),
    ("HGET", "获取哈希字段值", "HGET"),
    ("HGETALL", "获取所有哈希字段", "HGETALL"),
    ("LPUSH", "左插入列表", "LPUSH"),
    ("RPUSH", "右插入列表", "RPUSH"),
    ("LRANGE", "获取列表范围", "LRANGE"),
    ("SADD", "添加集合成员", "SADD"),
    ("SMEMBERS", "获取集合所有成员", "SMEMBERS"),
    ("KEYS", "查找所有匹配键", "KEYS"),
    ("FLUSHDB", "清空当前数据库", "FLUSHDB"),
]

http_items = [
    ("200 OK", "请求成功", "200"),
    ("201 Created", "资源创建成功", "201"),
    ("204 No Content", "请求成功但无返回内容", "204"),
    ("301 Moved Permanently", "永久重定向", "301"),
    ("302 Found", "临时重定向", "302"),
    ("304 Not Modified", "资源未修改（使用缓存）", "304"),
    ("400 Bad Request", "请求语法错误", "400"),
    ("401 Unauthorized", "未认证", "401"),
    ("403 Forbidden", "无权限访问", "403"),
    ("404 Not Found", "资源不存在", "404"),
    ("500 Internal Server Error", "服务器内部错误", "500"),
    ("502 Bad Gateway", "网关错误", "502"),
    ("503 Service Unavailable", "服务不可用", "503"),
]

docker_items = [
    ("docker run", "创建并启动容器", "docker run"),
    ("docker pull", "拉取镜像", "docker pull"),
    ("docker ps", "查看运行中的容器", "docker ps"),
    ("docker ps -a", "查看所有容器", "docker ps -a"),
    ("docker stop", "停止容器", "docker stop"),
    ("docker rm", "删除容器", "docker rm"),
    ("docker images", "查看本地镜像", "docker images"),
    ("docker build", "构建镜像", "docker build"),
    ("docker exec", "在容器中执行命令", "docker exec"),
    ("docker logs", "查看容器日志", "docker logs"),
    ("docker-compose up", "启动Compose服务", "docker-compose up"),
    ("docker-compose down", "停止Compose服务", "docker-compose down"),
]

css_items = [
    ("display: flex", "弹性盒布局", "display: flex"),
    ("display: grid", "网格布局", "display: grid"),
    ("position: absolute", "绝对定位", "position: absolute"),
    ("position: relative", "相对定位", "position: relative"),
    ("margin", "外边距", "margin"),
    ("padding", "内边距", "padding"),
    ("border", "边框", "border"),
    ("box-sizing: border-box", "盒尺寸计算方式", "box-sizing: border-box"),
    ("flex-direction", "弹性方向", "flex-direction"),
    ("justify-content", "主轴对齐", "justify-content"),
    ("align-items", "交叉轴对齐", "align-items"),
    ("grid-template-columns", "网格列模板", "grid-template-columns"),
]

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>开发者速查表 - cheat.xsanye.cn</title>
  <meta name="description" content="Git、SQL、Redis、正则、HTTP状态码等开发者常用速查表">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="src/style.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <div class="logo">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none"><rect x="3" y="3" width="7" height="7" rx="1" stroke="#D4AF37" stroke-width="2"/><rect x="14" y="3" width="7" height="7" rx="1" stroke="#D4AF37" stroke-width="2"/><rect x="3" y="14" width="7" height="7" rx="1" stroke="#D4AF37" stroke-width="2"/><rect x="14" y="14" width="7" height="7" rx="1" stroke="#D4AF37" stroke-width="2"/></svg>
        <span>开发者速查表</span>
      </div>
      <div class="search-box">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="7" stroke="#D4AF37" stroke-width="2"/><path d="M16 16L20 20" stroke="#D4AF37" stroke-width="2" stroke-linecap="round"/></svg>
        <input type="text" id="searchInput" placeholder="搜索命令或关键字..." autocomplete="off">
      </div>
    </div>
  </header>

  <main class="container">
    <nav class="category-tabs" id="categoryTabs">
      <button class="tab active" data-category="all">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><rect x="3" y="3" width="7" height="7" rx="1" stroke="currentColor" stroke-width="2"/><rect x="14" y="3" width="7" height="7" rx="1" stroke="currentColor" stroke-width="2"/><rect x="3" y="14" width="7" height="7" rx="1" stroke="currentColor" stroke-width="2"/><rect x="14" y="14" width="7" height="7" rx="1" stroke="currentColor" stroke-width="2"/></svg>
        全部
      </button>
      <button class="tab" data-category="git">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><circle cx="18" cy="18" r="3" stroke="currentColor" stroke-width="2"/><circle cx="6" cy="6" r="3" stroke="currentColor" stroke-width="2"/><path d="M6 21V9a9 9 0 009 9" stroke="currentColor" stroke-width="2"/></svg>
        Git
      </button>
      <button class="tab" data-category="sql">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><ellipse cx="12" cy="6" rx="8" ry="3" stroke="currentColor" stroke-width="2"/><path d="M4 6v6c0 1.657 3.582 3 8 3s8-1.343 8-3V6" stroke="currentColor" stroke-width="2"/><path d="M4 12v6c0 1.657 3.582 3 8 3s8-1.343 8-3v-6" stroke="currentColor" stroke-width="2"/></svg>
        SQL
      </button>
      <button class="tab" data-category="regex">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h10M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="19" cy="12" r="1" fill="currentColor"/></svg>
        Regex
      </button>
      <button class="tab" data-category="redis">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M12 2L2 7l10 5 10-5-10-5z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 17l10 5 10-5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 12l10 5 10-5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        Redis
      </button>
      <button class="tab" data-category="http">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="2"/><path d="M12 8v4l3 3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        HTTP
      </button>
      <button class="tab" data-category="docker">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><rect x="2" y="3" width="20" height="14" rx="2" stroke="currentColor" stroke-width="2"/><path d="M8 21h8M12 17v4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        Docker
      </button>
      <button class="tab" data-category="css">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M4 6h16M4 12h16M4 18h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        CSS
      </button>
    </nav>

    <div class="cheatsheet-grid" id="cheatsheetGrid">
''' + section("Git", "git", git_items) + '\n' + section("SQL", "sql", sql_items) + '\n' + section("Regex", "regex", regex_items) + '\n' + section("Redis", "redis", redis_items) + '\n' + section("HTTP", "http", http_items) + '\n' + section("Docker", "docker", docker_items) + '\n' + section("CSS", "css", css_items) + '''
    </div>
  </main>
  <script src="src/main.js"></script>
</body>
</html>'''

with open('/home/yock/cheatsheet/index.html', 'w') as f:
    f.write(html)

print("index.html written")
