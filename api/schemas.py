from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class CardItem(BaseModel):
    id: str
    date: str
    title: str
    source_name: str
    source_url: str
    source_type: str
    summary: str
    core_points: str
    why_important: str
    relation_to_goal: str
    reusable_ideas: str
    uncertainties: str
    action_suggestion: str
    relevance_score: int
    quality_score: int
    novelty_score: int
    final_score: int
    tags: str
    status: str
    selection_reason: str
    filter_reason: str
    user_state: str


class DailySummaryResponse(BaseModel):
    date: str
    top3: List[CardItem]
    trends: List[CardItem]
    action: Optional[CardItem]
    candidates: List[CardItem]
    stats: Dict[str, Any]
