"""
Layout grid representations for WordPress theme structure
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class LayoutSection(BaseModel):
    """A layout section (header, hero, content, footer)"""
    name: str  # "header", "hero", "content", "footer"
    columns: int = 12
    rows: int = 1
    layout: str = "flex"  # "flex" or "grid"
    children: List[Dict[str, Any]] = Field(default_factory=list)
    responsive: Dict[str, Any] = Field(default_factory=dict)


class ResponsiveBreakpoints(BaseModel):
    """Responsive breakpoints"""
    mobile: int = 480
    tablet: int = 768
    desktop: int = 1024
    wide: int = 1280


class LayoutStructure(BaseModel):
    """Complete layout structure extracted from Stitch"""
    grid_type: str = "css-grid"  # "css-grid" or "flexbox"
    breakpoints: List[int] = Field(default_factory=lambda: [480, 768, 1024, 1280])
    sections: List[LayoutSection] = Field(default_factory=list)
