import os
from fastapi import HTTPException
from sqlalchemy import (
    TIMESTAMP,
    Column,
    ForeignKey,
    Index,
    Integer,
    MetaData,
    String,
    Table,
    text as sql_text,
    Text,
)
from sqlalchemy.ext.asyncio import create_async_engine
from app.configs import DATABASE_URL


async def init_needed_tables_for_openai_agent() -> None:
    database_url = DATABASE_URL
    if not database_url:
        raise HTTPException(status_code=500, detail="DATABASE_URL is not set")
    engine = create_async_engine(database_url)
    metadata = MetaData()

    sessions_table = "agent_sessions"
    session = Table(
        sessions_table,
        metadata,
        Column("session_id", String(255), primary_key=True),
        Column(
            "created_at",
            TIMESTAMP(timezone=False),
            server_default=sql_text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        Column(
            "updated_at",
            TIMESTAMP(timezone=False),
            server_default=sql_text("CURRENT_TIMESTAMP"),
            onupdate=sql_text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
    )
    messages_table = "agent_messages"
    message = Table(
        messages_table,
        metadata,
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column(
            "session_id",
            String(255),
            ForeignKey(f"{sessions_table}.session_id", ondelete="CASCADE"),
            nullable=False,
        ),
        Column("message_data", Text, nullable=False),
        Column(
            "created_at",
            TIMESTAMP(timezone=False),
            server_default=sql_text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        Index(
            f"idx_{messages_table}_session_time",
            "session_id",
            "created_at",
        ),
        sqlite_autoincrement=True,
    )
    async with engine.begin() as conn:
        await conn.run_sync(metadata.create_all, checkfirst=True)
