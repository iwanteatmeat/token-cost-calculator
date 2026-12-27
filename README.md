# Token Cost Calculator

> 快速估算大语言模型 API 的词元费用，让每一笔预算心中有数。  
> Quickly estimate LLM API token costs and make your budget predictable.

[简体中文](#简体中文) | [English](#english)

---

## 简体中文

### 项目介绍

`token-cost-calculator` 是一个轻量级的 Python 词元（Token）费用计算工具。根据输入词元数量、输出词元数量、模型牌价及账户余额，快速估算 API 调用成本。

适用于 AI 应用开发、模型选型、自动化任务预算规划以及个人 API 用量管理。

**主要功能**

- 计算单次 API 调用费用。
- 估算当前余额可支持的完整调用次数。
- 根据每日调用次数估算每日开销。
- 支持自定义输入和输出词元牌价。
- 提供轻活、中活、重活三档参考预置。
- 支持命令行调用和 Python 函数调用。
- 仅使用 Python 标准库，无需第三方依赖。

### 安装

环境要求：Python 3.8 或更高版本。

下载或克隆项目后，进入项目目录：

```bash
cd token-cost-calculator
```

检查 Python 版本：

```bash
python --version
```

无需安装额外依赖即可使用。

### 命令行用法

#### 1. 计算中活费用

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000
```

预期计算结果：

```text
Input tokens:     5000
Output tokens:    2000
Cost per run:     $0.1200
Balance:          $100.00
Affordable runs:  833
Runs per day:     20
Daily cost:       $2.4000
```

#### 2. 自定义模型牌价

输入词元每百万 $10，输出词元每百万 $25：

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000 --input-price 10 --output-price 25
```

单次费用为 `$0.10`。

#### 3. 自定义余额和每日调用次数

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000 --balance 50 --runs-per-day 10
```

计算结果：

- 单次费用：$0.12
- 可运行次数：416 次
- 每日费用：$1.20

#### 4. 查看帮助

```bash
python token_cost.py --help
```

### 命令行参数

| 参数 | 类型 | 默认值 | 说明 |
|---|---|---:|---|
| `--input-tokens` | int | 必填 | 单次输入词元数量 |
| `--output-tokens` | int | 必填 | 单次输出词元数量 |
| `--input-price` | float | 8.0 | 每百万输入词元价格（美元） |
| `--output-price` | float | 40.0 | 每百万输出词元价格（美元） |
| `--balance` | float | 100.0 | 当前账户余额（美元） |
| `--runs-per-day` | int | 20 | 每日调用次数 |

### 三档预置表

以下计算采用默认牌价及预算：

- 输入价格：$8 / 百万词元
- 输出价格：$40 / 百万词元
- 账户余额：$100
- 每日调用：20 次

| 档位 | 输入词元 | 输出词元 | 单次费用 | 每日费用 | $100 可运行次数 |
|---|---:|---:|---:|---:|---:|
| 轻活 Light | 1,000 | 500 | $0.028 | $0.56 | 3,571 |
| 中活 Medium | 5,000 | 2,000 | $0.120 | $2.40 | 833 |
| 重活 Heavy | 20,000 | 8,000 | $0.480 | $9.60 | 208 |

推荐使用场景：

| 档位 | 典型场景 |
|---|---|
| 轻活 | 简短问答、文本分类、短句翻译 |
| 中活 | 代码生成、文章摘要、日常助手 |
| 重活 | 长文档分析、复杂推理、批量代码审查 |

以上预置仅供预算参考，实际词元消耗取决于具体任务。

### 计算公式

**输入费用**

```text
输入费用 = 输入词元数 × 输入牌价 / 1,000,000
```

**输出费用**

```text
输出费用 = 输出词元数 × 输出牌价 / 1,000,000
```

**单次费用**

```text
单次费用 = 输入费用 + 输出费用
```

**可运行次数**

```text
可运行次数 = floor(账户余额 / 单次费用)
```

**每日费用**

```text
每日费用 = 单次费用 × 每日调用次数
```

以中活为例：

```text
输入费用   = 5000 × 8 / 1,000,000  = $0.04
输出费用   = 2000 × 40 / 1,000,000 = $0.08
单次费用   = $0.04 + $0.08         = $0.12
可运行次数 = floor(100 / 0.12)     = 833
每日费用   = $0.12 × 20            = $2.40
```

### Python 函数 API

#### 函数签名

```python
estimate_cost(
    input_tokens,
    output_tokens,
    input_price=8.0,
    output_price=40.0,
    balance=100.0,
    runs_per_day=20,
)
```

#### 使用示例

```python
from token_cost import estimate_cost

result = estimate_cost(
    input_tokens=5000,
    output_tokens=2000,
    input_price=8.0,
    output_price=40.0,
    balance=100.0,
    runs_per_day=20,
)

print(f"单次费用：${result['cost_per_run']:.4f}")
print(f"可运行次数：{result['affordable_runs']}")
print(f"每日费用：${result['daily_cost']:.2f}")
```

输出：

```text
单次费用：$0.1200
可运行次数：833
每日费用：$2.40
```

#### 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|---|---|---:|---|
| `input_tokens` | int | 必填 | 输入词元数量 |
| `output_tokens` | int | 必填 | 输出词元数量 |
| `input_price` | float | 8.0 | 每百万输入词元价格 |
| `output_price` | float | 40.0 | 每百万输出词元价格 |
| `balance` | float | 100.0 | 可用余额 |
| `runs_per_day` | int | 20 | 每日运行次数 |

所有金额以美元（USD）为单位，所有参数均应为非负数。

#### 返回值

返回一个包含以下字段的字典（`dict`）：

| 字段 | 类型 | 说明 |
|---|---|---|
| `cost_per_run` | float | 单次运行费用 |
| `affordable_runs` | int 或 float | 当前余额可支持的完整运行次数 |
| `daily_cost` | float | 每日预计费用 |

示例：

```python
{
    "cost_per_run": 0.12,
    "affordable_runs": 833,
    "daily_cost": 2.4,
}
```

#### 边界情况

- 输入和输出词元均为零时，单次费用为 `0.0`。
- 单次费用为零时，可运行次数为 `float("inf")`，避免除零错误。
- 余额为零且单次费用大于零时，可运行次数为 `0`。
- 每日调用次数为零时，每日费用为 `0.0`。
- 可运行次数向下取整，仅计算余额能够支付的完整调用。

### 运行测试

项目使用 Python 内置的 `unittest` 测试框架。

运行全部测试：

```bash
python -m unittest discover -v
```

运行指定测试文件：

```bash
python -m unittest test_token_cost -v
```

运行单个测试：

```bash
python -m unittest test_token_cost.TestEstimateCost.test_medium_task_cost -v
```

测试覆盖：

- 默认牌价下的中活费用计算
- $100 余额对应的 833 次完整调用
- 零词元及单侧零词元
- 自定义输入和输出牌价
- 自定义余额
- 零余额
- 每日费用计算
- 零每日调用次数
- 免费牌价
- 三档预置费用

### 项目结构

```text
token-cost-calculator/
├── token_cost.py       # 核心计算逻辑及命令行入口
├── test_token_cost.py  # 单元测试
├── README.md           # 项目文档
└── LICENSE             # MIT 许可证
```

### 注意事项

本工具仅提供费用估算，不会调用任何模型 API，也不需要 API 密钥。

默认牌价仅作为计算示例，不代表任何模型供应商的实时定价。缓存折扣、批处理折扣、阶梯定价、税费及其他附加费用未纳入基础计算公式。实际费用请以服务商账单为准。

### 许可证

本项目采用 [MIT License](LICENSE) 开源许可证。

你可以自由使用、复制、修改、合并、发布、分发、再许可及商业使用本项目，但须在软件副本或实质性部分中保留原始版权声明和许可声明。

本软件按原样提供，不附带任何明示或默示的担保。完整许可条款请参阅 `LICENSE` 文件。

---

## English

### Introduction

`token-cost-calculator` is a lightweight Python utility for estimating the cost of Large Language Model (LLM) API calls based on token usage, model pricing, and available balance.

It is designed for AI application development, model comparison, automated workload budgeting, and personal API expense management.

**Features**

- Calculate the cost of a single API call.
- Estimate how many complete runs your balance can afford.
- Calculate daily spending based on usage frequency.
- Customize input and output token prices.
- Compare three reference workload presets.
- Use the calculator through the CLI or Python API.
- No third-party dependencies.

### Installation

Requirements: Python 3.8 or later.

After downloading or cloning the repository, enter the project directory:

```bash
cd token-cost-calculator
```

Check your Python version:

```bash
python --version
```

No additional dependencies are required.

### Command-Line Usage

#### 1. Estimate a medium workload

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000
```

Expected calculation results:

```text
Input tokens:     5000
Output tokens:    2000
Cost per run:     $0.1200
Balance:          $100.00
Affordable runs:  833
Runs per day:     20
Daily cost:       $2.4000
```

#### 2. Use custom pricing

Set input pricing to $10 per million tokens and output pricing to $25 per million tokens:

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000 --input-price 10 --output-price 25
```

The estimated cost per run is `$0.10`.

#### 3. Customize balance and daily usage

```bash
python token_cost.py --input-tokens 5000 --output-tokens 2000 --balance 50 --runs-per-day 10
```

Results:

- Cost per run: $0.12
- Affordable runs: 416
- Daily cost: $1.20

#### 4. Display help

```bash
python token_cost.py --help
```

### CLI Arguments

| Argument | Type | Default | Description |
|---|---|---:|---|
| `--input-tokens` | int | Required | Input tokens per run |
| `--output-tokens` | int | Required | Output tokens per run |
| `--input-price` | float | 8.0 | USD per million input tokens |
| `--output-price` | float | 40.0 | USD per million output tokens |
| `--balance` | float | 100.0 | Available balance in USD |
| `--runs-per-day` | int | 20 | Number of runs per day |

### Workload Presets

The following estimates use the default pricing and budget:

- Input price: $8 per million tokens
- Output price: $40 per million tokens
- Balance: $100
- Daily usage: 20 runs

| Preset | Input Tokens | Output Tokens | Cost per Run | Daily Cost | Runs with $100 |
|---|---:|---:|---:|---:|---:|
| Light | 1,000 | 500 | $0.028 | $0.56 | 3,571 |
| Medium | 5,000 | 2,000 | $0.120 | $2.40 | 833 |
| Heavy | 20,000 | 8,000 | $0.480 | $9.60 | 208 |

Typical use cases:

| Preset | Use Cases |
|---|---|
| Light | Short conversations, text classification, short translations |
| Medium | Code generation, article summarization, everyday assistants |
| Heavy | Long document analysis, complex reasoning, batch code reviews |

These presets are provided for budgeting purposes. Actual token usage depends on the workload.

### Calculation Formulas

**Input cost**

```text
input_cost = input_tokens × input_price / 1,000,000
```

**Output cost**

```text
output_cost = output_tokens × output_price / 1,000,000
```

**Cost per run**

```text
cost_per_run = input_cost + output_cost
```

**Affordable runs**

```text
affordable_runs = floor(balance / cost_per_run)
```

**Daily cost**

```text
daily_cost = cost_per_run × runs_per_day
```

Example for a medium workload:

```text
Input cost      = 5000 × 8 / 1,000,000  = $0.04
Output cost     = 2000 × 40 / 1,000,000 = $0.08
Cost per run    = $0.04 + $0.08         = $0.12
Affordable runs = floor(100 / 0.12)     = 833
Daily cost      = $0.12 × 20            = $2.40
```

### Python API

#### Function Signature

```python
estimate_cost(
    input_tokens,
    output_tokens,
    input_price=8.0,
    output_price=40.0,
    balance=100.0,
    runs_per_day=20,
)
```

#### Example

```python
from token_cost import estimate_cost

result = estimate_cost(
    input_tokens=5000,
    output_tokens=2000,
    input_price=8.0,
    output_price=40.0,
    balance=100.0,
    runs_per_day=20,
)

print(f"Cost per run: ${result['cost_per_run']:.4f}")
print(f"Affordable runs: {result['affordable_runs']}")
print(f"Daily cost: ${result['daily_cost']:.2f}")
```

Output:

```text
Cost per run: $0.1200
Affordable runs: 833
Daily cost: $2.40
```

#### Parameters

| Parameter | Type | Default | Description |
|---|---|---:|---|
| `input_tokens` | int | Required | Number of input tokens |
| `output_tokens` | int | Required | Number of output tokens |
| `input_price` | float | 8.0 | Price per million input tokens |
| `output_price` | float | 40.0 | Price per million output tokens |
| `balance` | float | 100.0 | Available balance |
| `runs_per_day` | int | 20 | Expected daily runs |

All monetary values are expressed in USD. All parameters should be non-negative.

#### Return Value

The function returns a dictionary (`dict`) containing the following fields:

| Field | Type | Description |
|---|---|---|
| `cost_per_run` | float | Estimated cost of one run |
| `affordable_runs` | int or float | Number of complete runs affordable with the balance |
| `daily_cost` | float | Estimated daily spending |

Example:

```python
{
    "cost_per_run": 0.12,
    "affordable_runs": 833,
    "daily_cost": 2.4,
}
```

#### Edge Cases

- Zero input and output tokens result in a cost of `0.0`.
- A zero cost per run returns `float("inf")` for affordable runs, avoiding division by zero.
- A zero balance with a positive cost per run results in zero affordable runs.
- Zero daily runs result in a daily cost of `0.0`.
- Affordable runs are rounded down to count only complete runs.

### Running Tests

The project uses Python's built-in `unittest` framework.

Run all tests:

```bash
python -m unittest discover -v
```

Run the test module:

```bash
python -m unittest test_token_cost -v
```

Run a specific test:

```bash
python -m unittest test_token_cost.TestEstimateCost.test_medium_task_cost -v
```

Test coverage includes:

- Medium workload cost with default pricing
- 833 complete runs with a $100 balance
- Zero input and output tokens
- Custom token pricing
- Custom balances
- Zero balance
- Daily cost calculation
- Zero daily runs
- Free token pricing
- All three workload presets

### Project Structure

```text
token-cost-calculator/
├── token_cost.py       # Core calculations and CLI entry point
├── test_token_cost.py  # Unit tests
├── README.md           # Project documentation
└── LICENSE             # MIT License
```

### Disclaimer

This calculator provides cost estimates only. It does not make model API requests or require an API key.

Default prices are illustrative and do not represent live pricing from any particular provider. The basic formulas do not account for caching discounts, batch discounts, tiered pricing, taxes, or additional fees. Refer to your provider's billing statement for actual charges.

### License

This project is licensed under the [MIT License](LICENSE).

You are free to use, copy, modify, merge, publish, distribute, sublicense, and sell copies of this software, provided that the original copyright notice and permission notice are included in all copies or substantial portions of the software.

The software is provided "as is", without warranty of any kind, express or implied. See the `LICENSE` file for the complete license terms.
