"""
Pydantic models for Stitch JSON parsing
Based on Stitch JSON export structure from AI design tool
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class DesignTokenColors(BaseModel):
    """Color design tokens from Stitch export"""
    primary: str
    secondary: str
    accent: Optional[str] = None
    text: Optional[str] = "#000000"
    background: Optional[str] = "#FFFFFF"


class DesignTokenTypography(BaseModel):
    """Typography design tokens"""
    fontFamily: str
    fontWeights: List[int]


class DesignTokenSpacing(BaseModel):
    """Spacing scale design tokens"""
    unit: int = 8
    scales: List[int] = Field(default_factory=lambda: [8, 16, 24, 32, 48, 64])


class DesignTokens(BaseModel):
    """Complete design token set"""
    colors: DesignTokenColors
    typography: Dict[str, DesignTokenTypography]
    spacing: DesignTokenSpacing


class StitchNode(BaseModel):
    """Recursive Stitch component node"""
    id: str
    type: str  # "container", "text", "image", "button", "heading", etc.
    content: Optional[str] = None
    props: Dict[str, Any] = Field(default_factory=dict)
    style: Dict[str, Any] = Field(default_factory=dict)
    layout: Optional[str] = None  # "flex", "grid"
    flexDirection: Optional[str] = None
    children: List["StitchNode"] = Field(default_factory=list)


# Enable recursive model
StitchNode.model_rebuild()


class Viewport(BaseModel):
    """Viewport dimensions"""
    width: int = 1024
    height: int = 768


class StitchJSON(BaseModel):
    """Root Stitch JSON export structure"""
    version: str
    viewport: Viewport = Field(default_factory=Viewport)
    designTokens: DesignTokens
    components: List[StitchNode] = Field(default_factory=list)
