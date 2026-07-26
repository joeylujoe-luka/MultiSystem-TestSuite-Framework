# Project Instructions

- 默认使用中文沟通，代码、命令和变量名使用英文。
- 新产品必须先创建 `product-profile.yaml`，再编写测试。
- 新需求先输出测试大纲，再编写测试用例。
- 测试环境配置只提交 `*.example.json`，真实凭证不得提交。
- 测试数据的创建与清理放在 fixture 或准备阶段，不散落在业务断言中。
- 新需求用例放入 `sandbox-testcase/`；稳定主流程才迁移到 `regression-tests/`。
- 修改后至少执行框架自测和目标产品的 `pytest --collect-only`。
