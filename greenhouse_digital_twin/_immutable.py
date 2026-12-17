"""Helpers for immutable, JSON-round-trippable configuration/state mappings."""

from __future__ import annotations

from types import MappingProxyType
from typing import Any, Mapping


def freeze_json_value(value: Any) -> Any:
    """Recursively freeze JSON-like containers without changing scalar values."""

    if isinstance(value, Mapping):
        return MappingProxyType({str(key): freeze_json_value(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(freeze_json_value(item) for item in value)
    return value


def thaw_json_value(value: Any) -> Any:
    """Return recursively mutable dict/list containers for serialization."""

    if isinstance(value, Mapping):
        return {str(key): thaw_json_value(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [thaw_json_value(item) for item in value]
    return value
