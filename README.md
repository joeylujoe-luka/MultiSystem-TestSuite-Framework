# MultiSystem TestSuite Framework

面向多个业务系统的通用自动化测试框架，沉淀从“产品接入、需求分析、环境准备、测试执行、结果留证到回归资产”的完整流程。

## 核心流程

```text
产品建档 -> 需求分析 -> 测试大纲 -> 环境/数据预检
        -> API / DB / UI 测试 -> 报告留证 -> 回归沉淀
```

## 目录结构

```text
.
├── framework/                      # 跨产品通用测试能力
├── config/                         # 环境配置模板，真实配置不入库
├── docs/                           # 流程与接入文档
├── scripts/init_product.py         # 新产品脚手架
├── templates/product/              # 产品目录模板
├── example-system-tests/           # 示例产品
│   ├── product-profile.yaml        # 产品档案
│   ├── fixtures/                   # 产品级扩展
│   ├── knowledge/                  # 源码、业务和页面知识
│   ├── api-design-doc/             # API 设计资料
│   ├── sandbox-testcase/           # 需求/迭代测试
│   └── regression-tests/           # 长期回归资产
├── tests/framework/                # 框架自身测试
├── conftest.py                     # 通用 pytest fixtures
├── pytest.ini
└── requirements.txt
```

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest tests/framework -v
```

Windows 激活命令：

```bat
.venv\Scripts\activate
```

## 创建新产品

```bash
python scripts/init_product.py order-center "订单中心"
```

生成：

```text
order-center-tests/
config/order-center/uat.example.json
```

然后完成四件事：

1. 填写 `order-center-tests/product-profile.yaml`。
2. 将 `config/order-center/uat.example.json` 复制为 `uat.json` 并填写测试环境配置。
3. 在 `fixtures/` 中补充产品特有登录、数据准备或业务操作。
4. 从 `sandbox-testcase/storyid_example/` 复制一个需求目录开始测试。

## 执行方式

```bash
# 框架自测
pytest tests/framework -v

# 示例产品（无真实配置时，外部 API 用例自动跳过）
pytest example-system-tests -v

# 指定环境
pytest order-center-tests -v --test-env=uat

# 指定配置文件
pytest order-center-tests -v --test-config=/secure/path/uat.json

# 按测试层次执行
pytest order-center-tests -m smoke
pytest order-center-tests -m api
pytest order-center-tests -m ui
pytest order-center-tests -m db
```

详细流程见 [docs/TEST_PROCESS.md](docs/TEST_PROCESS.md)，产品接入见 [docs/PRODUCT_ONBOARDING.md](docs/PRODUCT_ONBOARDING.md)。
