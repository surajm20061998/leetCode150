import torch
import math


def masked_softmax(x, mask):
    # Exclude invalid positions
    masked_x = x.masked_fill(~mask, float("-inf"))

    # Maximum per attention row
    max_x = masked_x.max(dim=-1, keepdim=True).values

    # Avoid NaNs for fully masked rows
    max_x = torch.where(
        torch.isfinite(max_x),
        max_x,
        torch.zeros_like(max_x)
    )

    # Stable exponentiation
    exp_x = torch.exp(masked_x - max_x)

    # Sum exponentials
    sum_exp = exp_x.sum(dim=-1, keepdim=True)

    # Avoid division by zero
    safe_sum = torch.where(
        sum_exp > 0,
        sum_exp,
        torch.ones_like(sum_exp)
    )

    return exp_x / safe_sum


def decode_step(
    Q_new,
    K_new,
    V_new,
    K_cache,
    V_cache,
    valid_lengths,
    capacity
):
    """
    One-token decode step using a preallocated KV cache.

    Q_new: [B, H, 1, D]
    K_new: [B, H, 1, D]
    V_new: [B, H, 1, Dv]

    K_cache: [B, H, capacity, D]
    V_cache: [B, H, capacity, Dv]

    valid_lengths: [B] number of previously cached tokens

    Returns:
        output: [B, H, 1, Dv]
        new_lengths: [B]

    Assumptions:
        - Q/K already have correct positional encoding.
        - Dropout is disabled.
        - Each batch entry appends exactly one token.
        - Cache is updated in place.
    """

    B, H, _, D = Q_new.shape
    Dv = V_new.shape[-1]

    # 1. Validate tensor shapes
    if K_new.shape != (B, H, 1, D):
        raise ValueError("Invalid K_new shape")

    if V_new.shape != (B, H, 1, Dv):
        raise ValueError("Invalid V_new shape")

    if K_cache.shape != (B, H, capacity, D):
        raise ValueError("Invalid K_cache shape")

    if V_cache.shape != (B, H, capacity, Dv):
        raise ValueError("Invalid V_cache shape")

    if valid_lengths.shape != (B,):
        raise ValueError("Invalid valid_lengths shape")

    # 2. Validate cache capacity before writing
    if torch.any(valid_lengths < 0):
        raise ValueError("Valid lengths cannot be negative")

    if torch.any(valid_lengths >= capacity):
        raise ValueError("KV cache capacity exceeded")

    # 3. Append new K/V for each batch entry
    for b in range(B):
        position = int(valid_lengths[b].item())

        K_cache[b, :, position, :] = K_new[b, :, 0, :]
        V_cache[b, :, position, :] = V_new[b, :, 0, :]

    # 4. Update valid lengths
    new_lengths = valid_lengths + 1

    # 5. Compute attention scores against cached keys
    scores = (
        Q_new @ K_cache.transpose(-2, -1)
    ) / math.sqrt(D)

    # 6. Construct valid-prefix mask
    positions = torch.arange(
        capacity,
        device=Q_new.device
    )

    valid_mask = (
        positions[None, :] < new_lengths[:, None]
    )

    # 7. Expand mask across heads and query dimension
    attention_mask = valid_mask[:, None, None, :]

    # 8. Compute attention probabilities
    attention_weights = masked_softmax(
        scores,
        attention_mask
    )

    # 9. Weighted sum of cached values
    output = attention_weights @ V_cache

    return output, new_lengths