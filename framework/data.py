"""测试数据读取。"""

from pathlib import Path
from typing import Any

import yaml


def load_yaml(path) -> Any:
    data_path = Path(path)
    if not data_path.exists():
        raise FileNotFoundError(f"测试数据不存在: {data_path}")
    return yaml.safe_load(data_path.read_text(encoding="utf-8"))
