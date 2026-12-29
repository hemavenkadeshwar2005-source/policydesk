"""User data export, erasure (preserving token budgets), and retention purging."""

from app import repo
from app.db import Database
from app.domain import User

ERASED = "[erased]"


def export_user_data(db: Database, user: User) -> dict[str, object]:
    """Return the signed-in user's profile, un-erased questions, tickets, and feedback."""
    with db.session() as conn:
        questions = [
            dict(row)
            for row in conn.execute(
                "SELECT question_masked, status, created_at FROM interactions "
                "WHERE tenant_id = ? AND user_id = ? AND question_masked != ? "
                "ORDER BY created_at",
                (user.tenant_id, user.id, ERASED),
            )
        ]
        tickets = [
            dict(row)
            for row in conn.execute(
                "SELECT id, title, body, category, status, created_at FROM tickets "
                "WHERE tenant_id = ? AND user_id = ? ORDER BY created_at",
                (user.tenant_id, user.id),
            )
        ]
        feedback = [
            dict(row)
            for row in conn.execute(
                "SELECT interaction_id, rating, created_at FROM feedback "
                "WHERE user_id = ? ORDER BY created_at",
                (user.id,),
            )
        ]
    return {
        "profile": {
            "email": user.email,
            "role": user.role,
            "departments": sorted(user.departments),
        },
        "questions": questions,
        "tickets": tickets,
        "feedback": feedback,
    }


def erase_user_data(db: Database, user: User, now: float) -> dict[str, int]:
    """Remove the person's text. Token counts stay, so budgets cannot be reset."""
    with db.session(write=True) as conn:
        feedback = conn.execute("DELETE FROM feedback WHERE user_id = ?", (user.id,)).rowcount
        questions = conn.execute(
            "UPDATE interactions SET question_masked = ?, user_id = ? WHERE user_id = ?",
            (ERASED, ERASED, user.id),
        ).rowcount
        tickets = conn.execute(
            "UPDATE tickets SET title = ?, body = ? WHERE user_id = ?",
            (ERASED, ERASED, user.id),
        ).rowcount
        conn.execute("DELETE FROM pending_actions WHERE user_id = ?", (user.id,))
        # Keep only ids and actions in the audit log, never the erased text.
        repo.add_audit(conn, user.tenant_id, user.id, "data_erased", "", now)
    return {"questions": questions, "feedback": feedback, "tickets": tickets}


def purge_old_text(db: Database, keep_days: int, now: float) -> int:
    """Erase question text and user links older than keep_days while preserving token usage."""
    cutoff = now - keep_days * 86_400
    with db.session(write=True) as conn:
        return conn.execute(
            "UPDATE interactions SET question_masked = ?, user_id = ? "
            "WHERE created_at < ? AND question_masked != ?",
            (ERASED, ERASED, cutoff, ERASED),
        ).rowcount
