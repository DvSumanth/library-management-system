
"""create library tables

Revision ID: 6936de66bd37
Revises:
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "6936de66bd37"
down_revision: Union[str, Sequence[str], None] = None
branch_labels = None
depends_on = None


def upgrade() -> None:

    # Create books table
    op.create_table(
        "books",
        sa.Column("book_id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("author", sa.String(255), nullable=False),
        sa.Column("isbn", sa.String(20), nullable=False),
        sa.Column("total_copies", sa.Integer(), nullable=False),
        sa.Column("available_copies", sa.Integer(), nullable=False),
        sa.CheckConstraint("total_copies >= 1"),
        sa.CheckConstraint("available_copies >= 0"),
        sa.CheckConstraint("available_copies <= total_copies"),
        sa.UniqueConstraint("isbn"),
    )

    # Create members table
    op.create_table(
        "members",
        sa.Column("member_id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("email", sa.String(255), nullable=False),
        sa.UniqueConstraint("email"),
    )

    # Create borrowings table
    op.create_table(
        "borrowings",
        sa.Column("borrowing_id", sa.Integer(), primary_key=True),
        sa.Column("book_id", sa.Integer(), nullable=False),
        sa.Column("member_id", sa.Integer(), nullable=False),
        sa.Column("borrow_date", sa.Date(), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=False),
        sa.Column("return_date", sa.Date(), nullable=True),
        sa.Column("late_fee", sa.Integer(), nullable=False),
        sa.Column("is_returned", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(["book_id"], ["books.book_id"]),
        sa.ForeignKeyConstraint(["member_id"], ["members.member_id"]),
        sa.CheckConstraint("due_date >= borrow_date"),
        sa.CheckConstraint(
            "return_date IS NULL OR return_date >= borrow_date"
        ),
        sa.CheckConstraint("late_fee >= 0"),
        sa.CheckConstraint(
            "(is_returned = FALSE AND return_date IS NULL) OR "
            "(is_returned = TRUE AND return_date IS NOT NULL)"
        ),
    )


def downgrade() -> None:
    op.drop_table("borrowings")
    op.drop_table("members")
    op.drop_table("books")
