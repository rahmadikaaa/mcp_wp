# WordPress Theme Generator - ADK + MCP

Advanced WordPress theme generation system using Google Agent Development Kit (ADK) and Model Context Protocol (MCP).

## Architecture

This system converts visual design data (Stitch JSON + screenshots) into production-ready WordPress themes compatible with Elementor.

### Components

1. **MCP Server** (`mcp_server/`): Exposes 8 specialized tools via Model Context Protocol
2. **ADK Agent** (`agent/`): Orchestrates theme generation using Gemini 2.5 Pro
3. **Runner** (`runner/`): Executes the agent pipeline (local or Cloud Run)
4. **Models** (`models/`): Pydantic schemas for validation

### 8-Tool Pipeline

1. `parse_stitch_json` - Parse and validate Stitch JSON export
2. `extract_layout_structure` - Extract responsive grid layout
3. `generate_component_tree` - Map to WordPress blocks
4. `generate_html_css` - Create HTML templates and CSS
5. `create_theme_json` - Generate theme.json (Block Theme schema)
6. `create_php_templates` - Create PHP files with Elementor support
7. `assemble_theme_folder` - Assemble complete folder structure
8. `zip_theme_folder` - Create downloadable ZIP archive

## Installation

```bash
# Clone repository
git clone https://github.com/your-org/adk-mcp-theme-generator.git
cd adk-mcp-theme-generator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials
```

## Usage

### Local Development

```bash
# Run theme generation
python runner/main.py
```

### Programmatic Usage

```python
import asyncio
from runner.main import run_theme_generation

# Your Stitch JSON export
stitch_json = """
{
  "version": "1.0",
  "designTokens": {...},
  "components": [...]
}
"""

# Generate theme
result = asyncio.run(run_theme_generation(
    stitch_json=stitch_json,
    theme_name="My Custom Theme"
))

# Save ZIP
import base64
zip_bytes = base64.b64decode(result['zip_base64'])
with open(result['zip_filename'], 'wb') as f:
    f.write(zip_bytes)
```

### Cloud Run Deployment

```bash
# Build and deploy
gcloud run deploy adk-theme-generator \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 4Gi \
  --cpu 2 \
  --timeout 3600
```

## Testing

```bash
# Run tests
pytest tests/
```

## Features

- ✅ Multimodal input (screenshot + Stitch JSON)
- ✅ WordPress Block Theme (FSE) generation
- ✅ Full Elementor compatibility
- ✅ Responsive design (480, 768, 1024, 1280px breakpoints)
- ✅ CSS isolation (no conflicts with Elementor)
- ✅ theme.json validation (WP 6.6 schema)
- ✅ Production-ready PHP templates
- ✅ Cloud Run deployment ready

## License

MIT License
# mcp_wp
# mcp_wp
# mcp_wp
# mcp_wp
# mcp_wp
# mcp_wp
