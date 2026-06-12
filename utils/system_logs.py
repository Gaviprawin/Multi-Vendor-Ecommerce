from database import SessionLocal

from models.audit_log_model import AuditLog


def create_audit_log(

    user_id,

    action,

    module
):

    db = SessionLocal()

    log = AuditLog(

        user_id=user_id,

        action=action,

        module=module
    )

    db.add(log)

    db.commit()