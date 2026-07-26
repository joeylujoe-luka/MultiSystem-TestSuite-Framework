"""跨产品 pytest 入口。"""

from pathlib import Path

import pytest

from framework.config import load_test_config
from framework.data import load_yaml
from framework.http_client import ApiClient
from framework.profile import find_product_profile, load_product_profile


def pytest_addoption(parser):
    group = parser.getgroup("multi-system-tests")
    group.addoption(
        "--test-env",
        action="store",
        default="uat",
        help="测试环境名称，例如 uat、sit、staging",
    )
    group.addoption(
        "--test-config",
        action="store",
        default=None,
        help="真实环境配置文件的绝对路径",
    )


@pytest.fixture(scope="session")
def project_root() -> Path:
    return Path(__file__).resolve().parent


@pytest.fixture(scope="session")
def test_env(pytestconfig) -> str:
    return pytestconfig.getoption("--test-env")


@pytest.fixture(scope="session")
def explicit_test_config(pytestconfig):
    return pytestconfig.getoption("--test-config")


@pytest.fixture
def product_profile(request):
    """根据当前测试文件向上寻找最近的 product-profile.yaml。"""
    profile_path = find_product_profile(Path(str(request.path)))
    if profile_path is None:
        pytest.skip("当前测试不属于产品目录，未找到 product-profile.yaml")
    return load_product_profile(profile_path)


@pytest.fixture
def test_config(project_root, product_profile, test_env, explicit_test_config):
    """加载当前产品的环境配置；未配置时返回空字典。"""
    return load_test_config(
        project_root=project_root,
        product_key=product_profile.product_key,
        environment=test_env,
        explicit_path=explicit_test_config,
    )


@pytest.fixture
def api_client(test_config):
    """通用 API Client；缺少 API 配置时跳过相关用例。"""
    api_config = test_config.get("api", {})
    base_url = api_config.get("base_url")
    if not base_url:
        pytest.skip("未配置 api.base_url，跳过外部 API 测试")
    client = ApiClient(
        base_url=base_url,
        default_headers=api_config.get("headers", {}),
        timeout=api_config.get("timeout", 30),
    )
    yield client
    client.close()


@pytest.fixture
def db_connection(test_config):
    """通用 MySQL 连接；产品未声明数据库配置时跳过。"""
    db_config = test_config.get("database", {})
    if not db_config.get("host"):
        pytest.skip("未配置 database.host，跳过数据库测试")

    import pymysql

    connection = pymysql.connect(
        host=db_config["host"],
        port=int(db_config.get("port", 3306)),
        user=db_config["username"],
        password=db_config["password"],
        database=db_config["database"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
    yield connection
    connection.close()


@pytest.fixture
def db_query(db_connection):
    """参数化只读查询助手。"""
    def query(sql, params=None):
        with db_connection.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()

    return query


@pytest.fixture
def logged_in_page(page, test_config):
    """通用 UI 登录入口，可由产品级 conftest 覆盖。"""
    ui_config = test_config.get("ui", {})
    login_url = ui_config.get("login_url") or ui_config.get("base_url")
    if not login_url:
        pytest.skip("未配置 ui.login_url，跳过 UI 测试")

    page.goto(login_url)
    username = ui_config.get("username")
    password = ui_config.get("password")
    selectors = ui_config.get("selectors", {})

    if username and password:
        page.locator(selectors.get("username", "input[name='username']")).fill(username)
        page.locator(selectors.get("password", "input[type='password']")).fill(password)
        page.locator(selectors.get("submit", "button[type='submit']")).click()
        page.wait_for_load_state("networkidle")

    return page


@pytest.fixture
def data_loader():
    return load_yaml
