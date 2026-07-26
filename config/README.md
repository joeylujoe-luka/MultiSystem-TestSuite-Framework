# 配置目录

每个产品使用 `config/<product-key>/<environment>.json` 保存真实环境配置。

仓库只提交 `*.example.json`，真实配置已由 `.gitignore` 排除。

也可以通过命令行指定仓库外配置：

```bash
pytest product-tests --test-config=/secure/path/uat.json
```

或设置环境变量：

```bash
export TEST_CONFIG_FILE=/secure/path/uat.json
```
