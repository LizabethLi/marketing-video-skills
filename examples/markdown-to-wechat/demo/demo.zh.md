# 从数学公式到代码实现：理解 Attention

Attention 将输入序列中的 Query、Key 和 Value 映射为上下文相关的表示。设每个注意力头的 Query 和 Key 维度为 $d_k$，缩放因子为 $1/\sqrt{d_k}$。

## 01 数学表达

Scaled Dot-Product Attention 的核心公式为：

$$
\operatorname{Attention}(Q,K,V) = \operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
$$

令 $S$ 为相似度矩阵，$A$ 为注意力权重矩阵，$O$ 为输出：

$$
\begin{aligned}
S &= \frac{QK^\top}{\sqrt{d_k}} \\
A &= \operatorname{softmax}(S) \\
O &= AV
\end{aligned}
$$

一个归一化权重矩阵的示例：

$$
A = \begin{bmatrix}
0.8 & 0.2 \\
0.3 & 0.7
\end{bmatrix}
$$

## 02 模型计算流程

```mermaid
flowchart TD
    Q[Query] --> S[Scaled Dot Product]
    K[Key] --> S
    S --> A[Softmax Weights]
    A --> M[Weighted Sum]
    V[Value] --> M
    M --> O[Attention Output]
```

图 1｜Scaled Dot-Product Attention 的计算流程。

## 03 PyTorch 实现

下面展示不含 mask 与 dropout 的简化实现。

```python
import math
import torch


def attention(q, k, v):
    d_k = q.size(-1)
    scores = q @ k.transpose(-2, -1)
    scores = scores / math.sqrt(d_k)
    weights = scores.softmax(dim=-1)
    return weights @ v
```

**关键点：** Softmax 沿 Key 维度归一化，再以权重对 Value 加权求和。

## 04 从模型到工程工作流

Mermaid 还可以描述一个包含验证环节的简化 Agent 执行流程：

```mermaid
flowchart TD
    U[User Task] --> P[Plan]
    P --> T[Tool Execution]
    T --> E{Evaluation}
    E -->|Pass| R[Final Response]
    E -->|Retry| P
```

> 从公式、算法到可执行系统，技术写作的核心始终是把复杂的逻辑表达清楚。
