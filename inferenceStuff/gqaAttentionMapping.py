import torch
import math


def gqa_attention(Q, K, V, padding_mask=None):
    """
    Grouped Query Attention (GQA).

    Q: [B, Hq, T, D]
    K: [B, Hkv, T, D]
    V: [B, Hkv, T, Dv]

    padding_mask: [B, T], True for valid tokens

    Returns:
        [B, Hq, T, Dv]

    Assumptions:
        - Hq is divisible by Hkv.
        - Causal self-attention.
        - Dropout is disabled.
        - Q/K/V contain finite values.
    """

    B, Hq, T, D = Q.shape
    Hkv = K.shape[1]
    Dv = V.shape[-1]

    # Validate head mapping and dimensions
    if Hkv < 1 or Hq % Hkv != 0:
        raise ValueError("Hq must be divisible by Hkv")

    if K.shape != (B, Hkv, T, D):
        raise ValueError("Invalid K shape")

    if V.shape != (B, Hkv, T, Dv):
        raise ValueError("Invalid V shape")

    group_size = Hq // Hkv

    # Split query heads into KV groups
    Q_grouped = Q.reshape(B, Hkv, group_size, T, D)

    # Insert a broadcast dimension for shared K heads
    K_grouped = K.unsqueeze(2)

    # Compute scaled attention scores
    scores = (
        Q_grouped @ K_grouped.transpose(-2, -1)
    ) / math.sqrt(D)

    # Construct lower-triangular causal mask
    causal_mask = torch.tril(
        torch.ones(T, T, dtype=torch.bool, device=Q.device)
    )

    # Combine causal and padding masks
    combined_mask = causal_mask

    if padding_mask is not None:
        if padding_mask.shape != (B, T):
            raise ValueError("Invalid padding mask shape")

        combined_mask = (
            causal_mask[None, None, None, :, :]
            & padding_mask[:, None, None, None, :]
        )

    # Mask invalid attention scores
    scores = scores.masked_fill(
        ~combined_mask,
        float("-inf")
    )

    # Stable softmax over key positions
    weights = torch.softmax(scores, dim=-1)

    # Broadcast V across query groups
    V_grouped = V.unsqueeze(2)

    # Weighted sum of shared values
    output = weights @ V_grouped

    # Restore the original query-head dimension
    output = output.reshape(B, Hq, T, Dv)

    # Zero outputs for padding query positions
    if padding_mask is not None:
        output = output.masked_fill(
            ~padding_mask[:, None, :, None],
            0.0
        )

    return output