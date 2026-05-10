# Employee Risk Classifier Update Bundle · 2026-04-14

这是一份给服务器侧 `opencode` 使用的**代码更新包说明**。

## 这次包里包含什么

- `employee-risk-classifier` service 的最新代码
- CLI 运行时改为优先读取 active profile
- `llm_profiles.json` 默认路径固定到 service 根目录
- `.env` 默认路径固定到 service 根目录

## 这次包里刻意不包含什么

为避免覆盖服务器现场真值，这个更新包**不包含**：

- `.venv`
- `.env`
- `config/llm_profiles.json`
- `var/logs/`
- `frontend/node_modules/`

服务器侧应继续保留已有：

- 独立虚拟环境
- 当前 `config/llm_profiles.json`
- 当前 `.env`

## 推荐部署方式

假设服务器上的 service 部署在：

```text
/opt/agentd-services/employee-risk-classifier/current
```

推荐流程：

1. 先备份当前目录
2. 解压本包到一个临时目录
3. 用本包中的代码文件覆盖服务器现有 service 代码
4. **不要覆盖**服务器现有：
   - `.env`
   - `config/llm_profiles.json`
   - `.venv`
5. 重启相关进程

## 覆盖后至少重启

- AgentD API
- AgentD worker
- 如果有独立常驻 `employee-risk-server`，也一并重启

## 更新后验收

至少执行两项：

1. `employee-risk-cli health`
2. 从 AgentD 中触发一次雇员分类 skill，确认：
   - 不再出现 `Connection error.`
   - `Task Output` 能持续输出进度
   - 输出文件正常回写到 session 工作区

## 参考说明

详细根因与修复建议见：

- `docs/guides/2026-04-14_employee_risk_cli_llm_profile_fix_brief.md`
