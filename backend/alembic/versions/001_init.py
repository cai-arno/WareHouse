"""init Revision ID: 001
Revises:
Create Date: 2026-04-27
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
import sqlmodel as sa_sqlmodel

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("phone", sa.String(length=20), unique=True),
        sa.Column("password_hash", sa.String(length=255)),
        sa.Column("role", sa.String(), server_default="student"),
        sa.Column("wx_openid", sa.String(length=64)),
        sa.Column("alipay_user_id", sa.String(length=64)),
        sa.Column("nickname", sa.String(length=100)),
        sa.Column("avatar_url", sa.String(length=500)),
        sa.Column("created_at", sa.DateTime()),
        sa.Column("updated_at", sa.DateTime()),
    )
    op.create_table(
        "chapters",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("subject", sa.String(length=50), nullable=False),
        sa.Column("grade", sa.Integer(), nullable=False),
        sa.Column("order_index", sa.Integer(), server_default="0"),
        sa.Column("parent_id", sa.String(), sa.ForeignKey("chapters.id")),
        sa.Column("exam_weight", sa.String(length=50)),
        sa.Column("created_at", sa.DateTime()),
    )
    op.create_table(
        "questions",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("answer", sa.Text(), nullable=False),
        sa.Column("analysis", sa.Text()),
        sa.Column("difficulty", sa.Integer(), nullable=False),
        sa.Column("question_type", sa.String(), nullable=False),
        sa.Column("source", sa.String(length=200)),
        sa.Column("source_year", sa.Integer()),
        sa.Column("source_type", sa.String()),
        sa.Column("score", sa.Integer(), server_default="5"),
        sa.Column("chapter_id", sa.String(), sa.ForeignKey("chapters.id"), nullable=False),
        sa.Column("created_at", sa.DateTime()),
    )
    op.create_table(
        "question_options",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("question_id", sa.String(), sa.ForeignKey("questions.id"), nullable=False),
        sa.Column("option_label", sa.String(length=1), nullable=False),
        sa.Column("option_content", sa.Text(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("question_options")
    op.drop_table("questions")
    op.drop_table("chapters")
    op.drop_table("users")
