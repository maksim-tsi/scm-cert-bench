from __future__ import annotations

import uuid
from typing import Any, Dict, List, Optional

from sqlalchemy import Float, String, Text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB, UUID as PG_UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class CttMaster(Base):
    __tablename__ = "ctt_master"

    id: Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    domain_tag: Mapped[str] = mapped_column(String, nullable=False)
    intent: Mapped[str] = mapped_column(Text, nullable=False)
    required_variables: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False)
    mathematical_constraints: Mapped[str] = mapped_column(Text, nullable=False)
    suggested_tools: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False)
    source_file: Mapped[str] = mapped_column(String, nullable=False)


class DomainRetail(Base):
    __tablename__ = "domain_retail"

    id: Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True)
    product_category: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    sales_volume: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    price: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    supplier_cost: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    replenishment_lead_time: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    stock_level: Mapped[Optional[float]] = mapped_column(Float, nullable=True)


class DomainPorts(Base):
    __tablename__ = "domain_ports"

    id: Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    entity_name: Mapped[str] = mapped_column(String, index=True, nullable=False)
    attributes: Mapped[Dict[str, Any]] = mapped_column(JSONB, nullable=False)


class StoryTemplate(Base):
    __tablename__ = "story_templates"

    id: Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    narrative_context: Mapped[str] = mapped_column(Text, nullable=False)
    logical_resolution: Mapped[str] = mapped_column(Text, nullable=False)

