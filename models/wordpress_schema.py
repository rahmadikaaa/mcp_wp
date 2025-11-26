"""
WordPress theme structure models
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class ThemeTemplate(BaseModel):
    """WordPress theme template"""
    name: str
    title: str
    postTypes: List[str] = Field(default_factory=lambda: ["page"])


class ColorPalette(BaseModel):
    """WordPress color palette entry"""
    name: str
    slug: str
    color: str


class FontFamily(BaseModel):
    """WordPress font family"""
    fontFamily: str
    slug: str
    name: str


class ThemeJSON(BaseModel):
    """WordPress theme.json structure (v2)"""
    schema_url: str = Field(
        alias="$schema",
        default="https://schemas.wp.org/wp/6.6/theme.json"
    )
    version: int = 2
    settings: Dict[str, Any] = Field(default_factory=dict)
    styles: Dict[str, Any] = Field(default_factory=dict)
    customTemplates: List[ThemeTemplate] = Field(default_factory=list)

    class Config:
        populate_by_name = True


class ThemeFolderStructure(BaseModel):
    """In-memory theme folder structure"""
    theme_name: str
    files: Dict[str, Any] = Field(default_factory=dict)
    file_count: int = 0
    total_size_bytes: int = 0
