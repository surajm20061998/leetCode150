import torch
import math


def masked_softmax(x, mask):
    # Replace invalid positions with -inf
    masked_x = x.masked_fill(~mask, float("-inf"))

    # Find the maximum score per query row
    max_x = masked_x.max(dim=-1, keepdim=True).values

    # Prevent -inf - (-inf) for fully masked rows
    max_x = torch.where(
        torch.isfinite(max_x),
        max_x,
        torch.zeros_like(max_x)
    )

    # Subtract maximum for numerical stability
    shifted = masked_x - max_x

    # Convert scores into nonnegative weights
    exp_x = torch.exp(shifted)

    # Calculate normalization denominator
    sum_exp = exp_x.sum(dim=-1, keepdim=True)

    # Avoid dividing by zero for fully masked rows
    safe_sum = torch.where(
        sum_exp > 0,
        sum_exp,
        torch.ones_like(sum_exp)
    )

    return exp_x / safe_sum


def causal_attention(Q, K, V, padding_mask=None):
    """
    Q: [B, H, T, D]
    K: [B, H, T, D]
    V: [B, H, T, Dv]

    padding_mask: [B, T], True for real tokens

    Returns:
        [B, H, T, Dv]

    Scale: 1 / sqrt(D)
    Dropout: disabled
    """

    B, H, T, D = Q.shape

    # 1. Compute scaled query-key similarity scores
    scores = (Q @ K.transpose(-2, -1)) / math.sqrt(D)

    # 2. Build causal mask: query i can attend only to keys j <= i
    causal_mask = torch.tril(
        torch.ones(T, T, dtype=torch.bool, device=Q.device)
    )

    # 3. Expand mask dimensions for broadcasting
    combined_mask = causal_mask[None, None, :, :]

    # 4. Exclude padding keys
    if padding_mask is not None:
        combined_mask = (
            combined_mask
            & padding_mask[:, None, None, :]
        )

    # 5. Convert allowed scores into attention probabilities
    attention_weights = masked_softmax(scores, combined_mask)

    # 6. Compute weighted sum of values
    output = attention_weights @ V

    # 7. Zero outputs corresponding to padding query positions
    if padding_mask is not None:
        output = output.masked_fill(
            ~padding_mask[:, None, :, None],
            0.0
        )

    return output