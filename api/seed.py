from database import SessionLocal, Base, engine
from database import Goal, Source
import uuid


def seed_data():
    db = SessionLocal()

    if not db.query(Goal).first():
        default_goal = Goal(
            id=str(uuid.uuid4()),
            name="AI Agent 前沿情报",
            description="跟踪 Mobile Use Agent、GUI Agent、Computer Use、Agent Runtime、MCP、SubAgent、多 Agent 编排、Android Automation 等方向的新论文、开源项目和官方产品变化。",
            strong_keywords="mobile agent, GUI agent, computer use, android agent, app agent, visual agent, multimodal agent, agent orchestration, planner, verifier, tool use, workflow, trajectory, memory, task automation, MCP, subagent, agent runtime",
            weak_keywords="LLM, large language model, AI agent, autonomous agent, multi-agent",
            exclude_keywords="funding only, hiring, generic chatbot, crypto, unrelated robotics, pure marketing",
            must_have_rules="必须有明确来源链接",
            boost_rules="一手官方源加分，有代码或 demo 加分",
            penalty_rules="二手转述降权，无实验或 benchmark 降权",
            top_count=3,
            candidate_count=10,
            min_score=55,
        )
        db.add(default_goal)

    if not db.query(Source).first():
        sources = [
            Source(id=str(uuid.uuid4()), name="arXiv RSS - cs.AI", type="paper", url="https://rss.arxiv.org/rss/cs.AI", enabled=True),
            Source(id=str(uuid.uuid4()), name="Hugging Face Daily Papers", type="paper", url="https://huggingface.co/papers", enabled=True),
            Source(id=str(uuid.uuid4()), name="GitHub Trending", type="repo", url="https://github.com/trending", enabled=True),
            Source(id=str(uuid.uuid4()), name="OpenAI News", type="official_blog", url="https://openai.com/news/", enabled=True),
            Source(id=str(uuid.uuid4()), name="Anthropic News", type="official_blog", url="https://www.anthropic.com/news", enabled=True),
        ]
        db.add_all(sources)

    db.commit()
    db.close()
