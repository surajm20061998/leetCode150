import torch 

def masked_softmax(x, mask):
    masked_x = x.masked_fill(~mask, float("-inf")) # Replace masked positions with --inf so their softmax probability becomes 0
    max_x = masked_x.max(dim=-1, keepdim=True).values # Find the maximum value in each for numerical stability 
    max_x = torch.where(
        torch.isfinite(max_x),
        max_x,
        torch.zeros_like(max_x)
    ) # Replace -inf maximums with 0 to avoid NaN when an entier row is masked
    shifted = masked_x - max_x # Subtract the row maximum to prevent overflow during exponentiation
    exp_x = torch.exp(shifted) # Compute Exponentials : masked positions (-inf) become 0
    sum_exp = exp_x.sum(dim=-1, keepdim=True) # Sum exponentials along the last dimension (softmax denominator)
    # Replace zero denominators with 1 to avoid division by zero for fully masked rows
    safe_sum = torch.where(
        sum_exp > 0,
        sum_exp,
        torch.ones_like(sum_exp)
    )
    # Normalize exponentials to probabilities; fully masked rows return all zeros
    return exp_x/safe_sum 