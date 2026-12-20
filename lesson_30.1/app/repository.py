from typing import Optional
from sqlalchemy import select, text
from sqlalchemy.orm import Session
from app.models import ExecutionResult


def check_connection(session: Session) -> bool:
    # Простий запит для перевірки доступності БД
    return session.execute(text("SELECT 1")).scalar() == 1


def save_result(session: Session, task_name: str, status: str, details: str) -> ExecutionResult:
    # Створюємо і зберігаємо новий запис (INSERT)
    record = ExecutionResult(task_name=task_name, status=status, details=details)
    session.add(record)
    session.commit()
    session.refresh(record)
    return record


def get_result_by_id(session: Session, record_id: int) -> Optional[ExecutionResult]:
    # Вибірка одного запису за первинним ключем (SELECT)
    return session.get(ExecutionResult, record_id)


def list_results(session: Session) -> list[ExecutionResult]:
    # Вибірка всіх записів, відсортованих за id
    stmt = select(ExecutionResult).order_by(ExecutionResult.id)
    return list(session.scalars(stmt).all())


def update_result_status(session: Session, record_id: int, new_status: str) -> Optional[ExecutionResult]:
    # Оновлення статусу існуючого запису (UPDATE)
    record = session.get(ExecutionResult, record_id)
    if record is None:
        return None
    record.status = new_status
    session.commit()
    session.refresh(record)
    return record


def delete_result(session: Session, record_id: int) -> bool:
    # Видалення запису з таблиці (DELETE)
    record = session.get(ExecutionResult, record_id)
    if record is None:
        return False
    session.delete(record)
    session.commit()
    return True