import allure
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


@allure.feature("Database Connection")
def test_database_connection(db_session):
    with allure.step("Перевірка з'єднання з базою даних"):
        assert check_connection(db_session) is True


@allure.feature("CRUD Operations: Insert")
def test_insert_and_select_result(db_session):
    with allure.step("Створення нового запису в БД"):
        created = save_result(
            db_session,
            task_name="smoke_check",
            status="PASSED",
            details="Initial insert verification",
        )
        assert created.id is not None

    with allure.step("Отримання запису за ID та перевірка його полів"):
        fetched = get_result_by_id(db_session, created.id)
        assert fetched is not None
        assert fetched.task_name == "smoke_check"
        assert fetched.status == "PASSED"

    with allure.step("Перевірка наявності запису в загальному списку результатів"):
        assert any(item.id == created.id for item in list_results(db_session))

    with allure.step("Видалення тестового запису після перевірки"):
        # Прибираємо тестові дані, щоб не засмічувати таблицю
        assert delete_result(db_session, created.id) is True


@allure.feature("CRUD Operations: Update")
def test_update_result(db_session):
    with allure.step("Створення початкового запису зі статусом PENDING"):
        created = save_result(
            db_session,
            task_name="update_check",
            status="PENDING",
            details="Waiting for completion",
        )

    with allure.step("Оновлення статусу запису на COMPLETED"):
        updated = update_result_status(db_session, created.id, "COMPLETED")
        assert updated is not None
        assert updated.status == "COMPLETED"

    with allure.step("Перевірка оновленого статусу в БД"):
        assert get_result_by_id(db_session, created.id).status == "COMPLETED"

    with allure.step("Очищення тестових даних"):
        assert delete_result(db_session, created.id) is True


@allure.feature("CRUD Operations: Delete")
def test_delete_result(db_session):
    with allure.step("Створення тимчасового запису для видалення"):
        created = save_result(
            db_session,
            task_name="delete_check",
            status="TEMP",
            details="To be deleted",
        )

    with allure.step("Видалення запису з бази даних"):
        assert delete_result(db_session, created.id) is True

    with allure.step("Перевірка, що видалений запис більше не існує в БД"):
        assert get_result_by_id(db_session, created.id) is None