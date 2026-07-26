"""示例产品级扩展入口。

跨产品通用 fixture 已由根 conftest.py 提供。本文件只放示例系统特有能力。
"""

import pytest


@pytest.fixture
def product_test_data_prefix():
    return "autotest_example_"
