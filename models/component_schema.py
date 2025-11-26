"""
Component tree definitions for WordPress blocks
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class BlockAttributes(BaseModel):
    """WordPress block attributes"""
    align: Optional[str] = None
    className: Optional[str] = None
    layout: Optional[Dict[str, Any]] = None
    style: Optional[Dict[str, Any]] = None
    content: Optional[str] = None
    level: Optional[int] = None  # For headings


class WordPressBlock(BaseModel):
    """WordPress block structure"""
    type: str  # "core/group", "core/paragraph", "core/heading", etc.
    attributes: BlockAttributes = Field(default_factory=BlockAttributes)
    innerBlocks: List["WordPressBlock"] = Field(default_factory=list)


# Enable recursive model
WordPressBlock.model_rebuild()


class ComponentTree(BaseModel):
    """Complete component tree"""
    tree: WordPressBlock
    validation: Dict[str, Any] = Field(
        default_factory=lambda: {"valid": True, "warnings": []}
    )
