# 接口自动化测试框架

基于 pytest 的接口自动化测试框架，支持数据驱动、多环境切换、失败重试、并发执行，产出 Allure 报告，并提供结果收集器供测试平台消费。

## 架构分层

| 目录 | 职责 |
|---|---|
| `config/` | 配置管理：多环境、敏感信息（.env） |
| `commons/` | 请求层（ApiClient）、断言层（Assertion）、日志 |
| `api/` | 业务封装层（API Object，如 GachaApi） |
| `fixtures/` | pytest fixture：client 前置准备 |
| `data/` | 用例数据（YAML，数据驱动） |
| `tests/` | 测试用例 |
| `utils/` | 结果收集器（解析 allure result.json） |
| `core/` | 测试基类（预留） |

## 快速开始

```powershell
# 1. 创建虚拟环境
python -m venv venv
venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行测试（从项目根目录执行）
pytest -v

# 4. 生成并打开报告
allure generate temps -o report --clean
allure open report

```

## 如何新增一条用例

在 data/api_cases.yaml 的 cases 列表里加一条即可，无需改代码：
```yaml
- name: "获取单条帖子"
  method: GET
  path: "/posts/1"
  check:
    status_code: 200
    field_equal:
      - ["$.id", 1]
```

支持的断言（check 字段）：status_code、field_equal、field_exists、field_type。

## 如何切换环境
### 方式1：命令行参数
pytest --env=prod

### 方式2：环境变量
set TEST_ENV=prod

## 结果收集
```python
from utils.result_collector import collect
report = collect("temps")   # 返回通过率/失败列表/耗时等结构化数据
```

## 并发执行
```powershell
pytest -n auto    # 按 CPU 核数自动开进程
```