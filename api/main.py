from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import get_db, Goal, Source, IntelligenceCard, JobLog
from schemas import DailySummaryResponse
from datetime import datetime, date
import uuid

app = FastAPI(title="get_your_data API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "version": "0.1.0"}


@app.get("/api/goals")
def list_goals(db: Session = Depends(get_db)):
    goals = db.query(Goal).all()
    return [{"id": g.id, "name": g.name, "description": g.description} for g in goals]


@app.get("/api/sources")
def list_sources(db: Session = Depends(get_db)):
    sources = db.query(Source).all()
    return [{
        "id": s.id,
        "name": s.name,
        "type": s.type,
        "url": s.url,
        "enabled": s.enabled,
        "frequency": s.frequency,
        "max_items": s.max_items,
    } for s in sources]


@app.get("/api/daily", response_model=DailySummaryResponse)
def get_daily(
    date: str = Query(default_factory=lambda: str(datetime.utcnow().date())),
    goal_id: str = Query(default=None),
    db: Session = Depends(get_db),
):
    if goal_id is None:
        goal = db.query(Goal).first()
        goal_id = goal.id if goal else "default"

    cards = db.query(IntelligenceCard).filter(
        IntelligenceCard.date == date,
        IntelligenceCard.goal_id == goal_id,
    ).all()

    top3 = [serialize_card(c) for c in cards if c.status == "top3"]
    trends = [serialize_card(c) for c in cards if c.status == "trend_evidence"]
    action = next((serialize_card(c) for c in cards if c.status == "action_evidence"), None)
    candidates = [serialize_card(c) for c in cards if c.status == "candidate"]

    if not top3:
        top3 = [fallback_card("示例高价值信息 1", "paper")]
    if len(trends) < 2:
        trends = [fallback_card("示例趋势判断", "news")] * (2 - len(trends))
    if not action:
        action = fallback_card("示例行动建议", "official_blog")
    if not candidates:
        candidates = [fallback_card(f"示例候选信息 {i+1}", "rss") for i in range(10)]

    stats = {
        "total_collected": 0,
        "deduped": 0,
        "filtered": 0,
        "top3": len(top3),
        "trends": len(trends),
        "action": 1 if action else 0,
        "candidates": len(candidates),
    }

    return {
        "date": date,
        "top3": top3,
        "trends": trends,
        "action": action,
        "candidates": candidates,
        "stats": stats,
    }


@app.get("/api/cards")
def list_cards(
    date: str = Query(None),
    goal_id: str = Query(None),
    status: str = Query(None),
    db: Session = Depends(get_db),
):
    q = db.query(IntelligenceCard)
    if date:
        q = q.filter(IntelligenceCard.date == date)
    if goal_id:
        q = q.filter(IntelligenceCard.goal_id == goal_id)
    if status:
        q = q.filter(IntelligenceCard.status == status)
    cards = q.order_by(IntelligenceCard.final_score.desc()).all()
    return [serialize_card(c) for c in cards]


@app.get("/api/cards/{card_id}")
def get_card(card_id: str, db: Session = Depends(get_db)):
    card = db.query(IntelligenceCard).filter(IntelligenceCard.id == card_id).first()
    if not card:
        return {"error": "Card not found"}, 404
    return serialize_card(card)


@app.post("/api/jobs/run")
def run_job(db: Session = Depends(get_db)):
    job = JobLog(
        id=str(uuid.uuid4()),
        job_type="manual_collect",
        status="running",
        started_at=datetime.utcnow(),
    )
    db.add(job)
    db.commit()
    return {"job_id": job.id, "status": "running"}


@app.get("/api/jobs")
def list_jobs(limit: int = 20, db: Session = Depends(get_db)):
    jobs = db.query(JobLog).order_by(JobLog.started_at.desc()).limit(limit).all()
    return [{
        "id": j.id,
        "job_type": j.job_type,
        "status": j.status,
        "started_at": j.started_at.isoformat() if j.started_at else None,
        "finished_at": j.finished_at.isoformat() if j.finished_at else None,
        "error_message": j.error_message,
    } for j in jobs]


def serialize_card(card: IntelligenceCard):
    return {
        "id": card.id,
        "date": card.date,
        "title": card.title,
        "source_name": card.source_name,
        "source_url": card.source_url,
        "source_type": card.source_type,
        "summary": card.summary or "",
        "core_points": card.core_points or "",
        "why_important": card.why_important or "",
        "relation_to_goal": card.relation_to_goal or "",
        "reusable_ideas": card.reusable_ideas or "",
        "uncertainties": card.uncertainties or "",
        "action_suggestion": card.action_suggestion or "",
        "relevance_score": card.relevance_score or 0,
        "quality_score": card.quality_score or 0,
        "novelty_score": card.novelty_score or 0,
        "final_score": card.final_score or 0,
        "tags": card.tags or "",
        "status": card.status or "candidate",
        "selection_reason": card.selection_reason or "",
        "filter_reason": card.filter_reason or "",
        "user_state": card.user_state or "unread",
    }


def fallback_card(title: str, source_type: str):
    return {
        "id": str(uuid.uuid4()),
        "date": str(date.today()),
        "title": title,
        "source_name": "示例来源",
        "source_url": "https://example.com",
        "source_type": source_type,
        "summary": "这是示例数据，用于验证页面布局。",
        "core_points": "",
        "why_important": "",
        "relation_to_goal": "",
        "reusable_ideas": "",
        "uncertainties": "",
        "action_suggestion": "",
        "relevance_score": 80,
        "quality_score": 75,
        "novelty_score": 70,
        "final_score": 75,
        "tags": "示例",
        "status": "candidate",
        "selection_reason": "",
        "filter_reason": "",
        "user_state": "unread",
    }
