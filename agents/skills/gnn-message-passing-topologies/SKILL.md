---
name: gnn-message-passing-topologies
id: ISS-109
token_budget: 800
chain_with: [svd-qr-cholesky-conditioned-linalg, se3-so3-lie-algebra-kinematics, transformer-flash-attention-math]
description: "Graph Neural Networks (GCN, GATv2, GIN, E(3)-Equivariant MPNNs), sparse CSR/COO scatter-gather, over-smoothing mitigation, and graph batching."
---
# `gnn-message-passing-topologies` (ISS-109)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Graph Neural Networks (GCN, GATv2, GIN, E(3)-Equivariant MPNNs), sparse CSR/COO scatter-gather, over-smoothing mitigation, and graph batching.
- **Chain (`chain_with`)**: `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `se3-so3-lie-algebra-kinematics` (ISS-141) -> `transformer-flash-attention-math` (ISS-104) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Xu Weisfeiler-Lehman & Permutation-Equivariance Law: Any message-passing layer $h_v^{(l)} = \phi\left(h_v^{(l-1)}, \bigoplus_{u \in \mathcal{N}(v)} \psi(h_v^{(l-1)}, h_u^{(l-1)}, e_{uv})\right)$ must use a permutation-invariant aggregator $\bigoplus \in \{\text{sum}, \text{mean}, \text{max}\}$ (`sum` for injective multiset expressiveness in GIN) and satisfy $f(P X, P A P^T) = P f(X, A)$ for every permutation matrix $P$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Batch variable-size graphs into a single disconnected block-diagonal sparse adjacency matrix (`edge_index` offset by cumulative node counts `ptr`) with a `batch` node-to-graph index vector for zero-padding execution.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Add self-loops ($\tilde{A} = A + I$) and symmetric degree normalization ($\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2}$) with zero-degree node guards ($\max(d_v, 1)$).
2. In 3D physical/molecular graphs (`E(n)`/`SE(3)` equivariance), message functions must depend only on relative distances $\|\vec{r}_i - \vec{r}_j\|$ and invariant inner products so predictions rotate/translate equivariantly.
3. Prevent over-smoothing in deep GNNs (`> 4` layers) using residual skip connections, PairNorm/GraphNorm, or DropEdge.
4. Use dynamic attention (`GATv2`: $a^T \text{LeakyReLU}(W [h_i \| h_j])$) instead of static GAT1 where query ranking cannot depend on the query node.
5. Verify permutation equivariance numerically by shuffling node indices with a random permutation $\pi$ and asserting `f(P(G)) == P(f(G))`.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
