# get_your_data

定向情报工作台：面向 AI / Agent / Mobile Use Agent 等前沿方向的每日信息采集、清洗、评分与展示系统。

## 项目定位

不是普通 AI 新闻站，也不是全网爬虫，而是一个可配置的个人/团队情报工作台。

核心目标：

- 每天快速看到 3 条最重要信息、2 个趋势判断、1 个行动建议。
- 保留 10 条非重要候选信息，避免漏掉潜在线索。
- 每条信息必须保留来源链接，禁止无来源摘要。
- 前端可配置关注目标、信息来源、筛选条件和输出规则。
- 每日采集结果可追溯，能看到信息为什么被保留或过滤。

## 技术栈

- 前端：Next.js 14 + React + Tailwind CSS
- 后端：Python FastAPI
- 数据库：SQLite（MVP）→ PostgreSQL
- 定时采集：Python 脚本 + cron（本地/服务器）
- LLM 调用：Kimi/DeepSeek/Z.AI/Anthropic
- 部署：Vercel（验证）→ 阿里云 ECS（生产）

## 安装运行

```bash
# 1. 安装前端依赖
cd web
pnpm install
pnpm dev

# 2. 安装后端依赖
cd ../api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## 默认内置主题

- Mobile Use Agent
- GUI Agent
- Computer Use
- Agent Orchestration
- SubAgent
- Agent Runtime
- MCP
- Android Automation
- AI Agent Productization

## 开发阶段

详见 `docs/hermes_info_intelligence_site_dev_plan.md`。

## License

MIT
