import pytest
from app.db import get_session, init_db
from app.repository import (
    check_connection,
    delete_result,
    get_result_by_id,
    list_results,
    save_result,
    update_result_status,
)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    # Ініціалізуємо схему БД один раз перед усіма тестами в модулі
    init_db()
    yield


@pytest.fixture
def db_session():
    # Окрема сесія на кожен тест із гарантованим закриттям після завершення
    session = get_session()
    try:
        yield session
    finally:
        session.close()


def test_database_connection(db_session):
    assert check_connection(db_session) is True


def test_insert_and_select_result(db_session):
    created = save_result(
        db_session,
        task_name="smoke_check",
        status="PASSED",
        details="Initial insert verification",
    )
    assert created.id is not None

    fetched = get_result_by_id(db_session, created.id)
    assert fetched is not None
    assert fetched.task_name == "smoke_check"
    assert fetched.status == "PASSED"
    assert any(item.id == created.id for item in list_results(db_session))

    # Прибираємо тестові дані, щоб не засмічувати таблицю
    assert delete_result(db_session, created.id) is True


def test_update_result(db_session):
    created = save_result(
        db_session,
        task_name="update_check",
        status="PENDING",
        details="Waiting for completion",
    )

    updated = update_result_status(db_session, created.id, "COMPLETED")
    assert updated is not None
    assert updated.status == "COMPLETED"
    assert get_result_by_id(db_session, created.id).status == "COMPLETED"

    assert delete_result(db_session, created.id) is True


def test_delete_result(db_session):
    created = save_result(
        db_session,
        task_name="delete_check",
        status="TEMP",
        details="To be deleted",
    )

    assert delete_result(db_session, created.id) is True
    assert get_result_by_id(db_session, created.id) is None