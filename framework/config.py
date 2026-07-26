"""真实测试环境配置加载。"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional


class TestConfigError(ValueError):
    """测试配置无效。"""


def load_test_config(
    project_root: Path,
    product_key: str,
    environment: str,
    explicit_path: Optional[str] = None,
) -> Dict[str, Any]:
    configured_path = explicit_path or os.getenv("TEST_CONFIG_FILE")
    path = (
        Path(configured_path).expanduser()
        if configured_path
        else project_root / "config" / product_key / f"{environment}.json"
    )

    if not path.exists():
        return {}

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise TestConfigError(f"配置文件不是合法 JSON: {path}: {exc}") from exc

    if not isinstance(data, dict):
        raise TestConfigError(f"配置文件顶层必须是对象: {path}")
    return data
