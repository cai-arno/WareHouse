"""add_pets Revision ID: 002
Revises: 001
Create Date: 2026-04-29
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "002"
down_revision: Union[str, None] = "001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "pets",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("user_id", sa.String(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("name", sa.String(length=50), server_default="我的宠物"),
        sa.Column("pet_type", sa.String(), server_default="cat"),
        sa.Column("hunger", sa.Integer(), server_default="80"),
        sa.Column("mood", sa.Integer(), server_default="80"),
        sa.Column("experience", sa.Integer(), server_default="0"),
        sa.Column("level", sa.Integer(), server_default="1"),
        sa.Column("created_at", sa.DateTime(), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(), server_default=sa.func.now()),
    )
    op.create_index("ix_pets_user_id", "pets", ["user_id"])


def downgrade() -> None:
    op.drop_index("ix_pets_user_id", "pets")
    op.drop_table("pets")
