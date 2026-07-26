"""产品档案读取与校验。"""

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

import yaml


class ProductProfileError(ValueError):
    """产品档案不符合框架契约。"""


@dataclass(frozen=True)
class ProductProfile:
    path: Path
    raw: Dict[str, Any]

    @property
    def product(self) -> Dict[str, Any]:
        return self.raw["product"]

    @property
    def product_key(self) -> str:
        return str(self.product["key"])

    @property
    def product_name(self) -> str:
        return str(self.product["name"])

    @property
    def rules(self) -> Dict[str, Any]:
        return self.raw.get("rules", {})


def load_product_profile(path: Path) -> ProductProfile:
    path = Path(path).resolve()
    if not path.exists():
        raise ProductProfileError(f"产品档案不存在: {path}")

    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    product = data.get("product")
    if not isinstance(product, dict):
        raise ProductProfileError("产品档案必须包含 product 对象")

    missing = [key for key in ("key", "name", "directory") if not product.get(key)]
    if missing:
        raise ProductProfileError(f"product 缺少字段: {', '.join(missing)}")

    return ProductProfile(path=path, raw=data)


def find_product_profile(start: Path) -> Optional[Path]:
    current = start.resolve()
    if current.is_file():
        current = current.parent

    for directory in (current, *current.parents):
        candidate = directory / "product-profile.yaml"
        if candidate.exists():
            return candidate
    return None
