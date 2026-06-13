"""prove the shared chain advances independently of the parked legacy chain

Intentionally a no-op: its only observable effect is alembic_version_oss
moving from the root to this revision in both editions.

Revision ID: o00000000002
Revises: o00000000001
Create Date: 2026-06-12 00:00:09.000000

"""

from typing import Sequence, Union

# revision identifiers, used by Alembic.
revision: str = "o00000000002"
down_revision: Union[str, None] = "o00000000001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
