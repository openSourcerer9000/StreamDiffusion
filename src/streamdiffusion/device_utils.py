from typing import Optional

import torch


def getDevice() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if hasattr(torch, "mps") and torch.mps.is_available():
        return torch.device("mps")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def get_backend() -> Optional[object]:
    if torch.cuda.is_available():
        return torch.cuda
    if hasattr(torch, "mps") and torch.mps.is_available():
        return torch.mps
    if torch.backends.mps.is_available():
        return torch.mps
    return None
