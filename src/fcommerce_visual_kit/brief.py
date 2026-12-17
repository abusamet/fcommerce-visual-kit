# SPDX-License-Identifier: MIT
"""Product-brief model and validation for fcommerce-visual-kit."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

CATEGORIES = ("fashion", "electronics", "beauty", "food", "home", "other")
LANGUAGES = ("bn", "banglish", "en", "bn-en", "all")


def _clean_str(value: Any, name: str, *, required: bool = False) -> str:
    """Return a stripped string, raising a clear error for bad input."""
    if value is None:
        if required:
            raise ValueError(f"brief.{name} is required")
        return ""
    if not isinstance(value, str):
        raise ValueError(f"brief.{name} must be a string")
    cleaned = value.strip()
    if required and not cleaned:
        raise ValueError(f"brief.{name} must not be empty")
    return cleaned


def _clean_list(value: Any, name: str) -> list[str]:
    """Return a list of non-empty strings from a list or comma string."""
    if value is None:
        return []
    if isinstance(value, str):
        items = [part.strip() for part in value.split(",")]
    elif isinstance(value, (list, tuple)):
        items = []
        for item in value:
            if not isinstance(item, str):
                raise ValueError(f"brief.{name} must contain only strings")
            items.append(item.strip())
    else:
        raise ValueError(f"brief.{name} must be a list of strings")
    return [item for item in items if item]


@dataclass(frozen=True)
class Brief:
    """A validated product brief supplied by the seller.

    Only facts in the brief may appear in generated copy. In particular,
    ``offer_text`` and ``price`` are echoed only when the seller supplies
    them; the kit never invents a price, discount, stock, or delivery claim.
    """

    product_name: str
    category: str = "other"
    features: list[str] = field(default_factory=list)
    colours: list[str] = field(default_factory=list)
    target_audience: str = ""
    offer_text: str = ""
    price: str = ""
    brand_name: str = ""
    language: str = "all"

    def to_dict(self) -> dict[str, Any]:
        """Return the brief as a JSON-serializable dict."""
        return {
            "product_name": self.product_name,
            "category": self.category,
            "features": list(self.features),
            "colours": list(self.colours),
            "target_audience": self.target_audience,
            "offer_text": self.offer_text,
            "price": self.price,
            "brand_name": self.brand_name,
            "language": self.language,
        }


def normalize_brief(raw: Mapping[str, Any] | Brief) -> Brief:
    """Validate ``raw`` (dict or Brief) and return a :class:`Brief`.

    Accepted aliases: ``product`` for ``product_name``, ``colors`` for
    ``colours``, ``brand`` for ``brand_name``, ``audience`` for
    ``target_audience``, ``offer`` for ``offer_text``, and ``price_text``
    for ``price``.
    """
    if isinstance(raw, Brief):
        raw = raw.to_dict()
    if not isinstance(raw, Mapping):
        raise ValueError("brief must be a JSON object / dict")

    def pick(*names: str) -> Any:
        for name in names:
            if name in raw and raw[name] not in (None, ""):
                return raw[name]
        return None

    product_name = _clean_str(
        pick("product_name", "product"), "product_name", required=True
    )
    category = _clean_str(pick("category"), "category").lower() or "other"
    if category not in CATEGORIES:
        raise ValueError(
            f"brief.category must be one of {', '.join(CATEGORIES)}; got {category!r}"
        )
    language = _clean_str(pick("language"), "language").lower() or "all"
    if language not in LANGUAGES:
        raise ValueError(
            f"brief.language must be one of {', '.join(LANGUAGES)}; got {language!r}"
        )
    return Brief(
        product_name=product_name,
        category=category,
        features=_clean_list(pick("features"), "features"),
        colours=_clean_list(pick("colours", "colors", "colour", "color"), "colours"),
        target_audience=_clean_str(
            pick("target_audience", "audience"), "target_audience"
        ),
        offer_text=_clean_str(pick("offer_text", "offer"), "offer_text"),
        price=_clean_str(pick("price", "price_text"), "price"),
        brand_name=_clean_str(pick("brand_name", "brand"), "brand_name"),
        language=language,
    )
