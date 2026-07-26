#!/usr/bin/env python3
"""根据 templates/product 创建新的产品测试目录。"""

import argparse
import re
from pathlib import Path


def validate_key(value: str) -> str:
    if not re.fullmatch(r"[a-z][a-z0-9-]*", value):
        raise argparse.ArgumentTypeError(
            "product_key 只能包含小写字母、数字和连字符，并以字母开头"
        )
    return value


def render_template(text: str, product_key: str, product_name: str) -> str:
    return (
        text.replace("{{PRODUCT_KEY}}", product_key)
        .replace("{{PRODUCT_NAME}}", product_name)
        .replace("{{PRODUCT_DIRECTORY}}", f"{product_key}-tests")
    )


def create_product(project_root: Path, product_key: str, product_name: str):
    template_root = project_root / "templates" / "product"
    product_root = project_root / f"{product_key}-tests"
    config_root = project_root / "config" / product_key

    if product_root.exists():
        raise FileExistsError(f"产品目录已存在: {product_root}")

    for source in template_root.rglob("*"):
        if source.is_dir():
            continue
        relative = source.relative_to(template_root)
        target_name = relative.name.removesuffix(".tmpl")
        relative_target = relative.with_name(target_name)

        if relative.parts[0] == "config":
            relative_target = Path(*relative_target.parts[1:])
            target = config_root / relative_target
        else:
            target = product_root / relative_target

        target.parent.mkdir(parents=True, exist_ok=True)
        rendered = render_template(
            source.read_text(encoding="utf-8"),
            product_key=product_key,
            product_name=product_name,
        )
        target.write_text(rendered, encoding="utf-8")

    return product_root, config_root


def main():
    parser = argparse.ArgumentParser(description="创建新产品测试框架")
    parser.add_argument("product_key", type=validate_key, help="英文产品标识")
    parser.add_argument("product_name", help="产品显示名称")
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    product_root, config_root = create_product(
        project_root, args.product_key, args.product_name
    )
    print(f"已创建产品目录: {product_root}")
    print(f"已创建配置模板: {config_root}")


if __name__ == "__main__":
    main()
