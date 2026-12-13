# From Math to Code: Understanding Attention

Attention maps queries, keys and values in an input sequence to context-dependent representations. For each head, the queries and keys have dimension $d_k$, so the scale factor is $1/\sqrt{d_k}$.

## 01 Mathematical formulation

The equation for scaled dot-product attention is

$$
\operatorname{Attention}(Q,K,V) = \operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
$$

Let $S$ be the similarity matrix, $A$ the attention weights, and $O$ the output.

$$
\begin{aligned}
S &= \frac{QK^\top}{\sqrt{d_k}} \\
A &= \operatorname{softmax}(S) \\
O &= AV
\end{aligned}
$$

An example of a normalized weight matrix

$$
A = \begin{bmatrix}
0.8 & 0.2 \\
0.3 & 0.7
\end{bmatrix}
$$

## 02 How attention works

```mermaid
flowchart TD
    Q[Query] --> S[Scaled Dot Product]
    K[Key] --> S
    S --> A[Softmax Weights]
    A --> M[Weighted Sum]
    V[Value] --> M
    M --> O[Attention Output]
```

Figure 1 | Scaled dot-product attention.

## 03 PyTorch implementation

This simplified implementation omits masking and dropout.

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

**Key idea** Softmax normalizes the scores across keys. The resulting weights determine the weighted sum of the values.

## 04 From models to engineering workflows

Mermaid can also describe an agent workflow with a verification step.

```mermaid
flowchart TD
    U[User Task] --> P[Plan]
    P --> T[Tool Execution]
    T --> E{Evaluation}
    E -->|Pass| R[Final Response]
    E -->|Retry| P
```

> Technical writing makes complex ideas clear, from equations and algorithms to working systems.
