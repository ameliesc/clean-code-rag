#!/usr/bin/env python3

from typing import List, Literal, Optional
from pydantic import BaseModel, Field, confloat

Score01 = confloat(ge=0.0, le=1.0)
Dimension = Literal["Hazard", "Guidance", "Location", "Time", "Source"]


class InfoPoint(BaseModel):
    label: str  # e.g., "Hazard1"
    dimension: Dimension  # e.g., "Hazard"
    question: str
    answer: str  # free-text extracted/summary
    score: Score01  # 0..1
    included: bool = Field(
        ..., description="Whether this information is present in the message"
    )


class MessageMeta(BaseModel):
    locale: str = "en"
    hazard_type: Optional[str] = None
    audience: Optional[str] = None
    source_doc_id: Optional[str] = None


class ScoredMessage(BaseModel):
    message_id: str
    original_title: str
    original_body: str
    meta: MessageMeta
    info_points: List[InfoPoint]
    overall_score: Score01
    model_name: str
    model_timestamp: str
