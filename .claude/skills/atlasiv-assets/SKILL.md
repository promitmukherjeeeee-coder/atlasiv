---
name: atlasiv-assets
description: Use for ATLASIV map, geography and art-asset pipelines (QGIS, GDAL, Python, Inkscape, ImageMagick, Blender, Krita or GIMP, Audacity).
---
# Asset and geography pipeline
- Geography: use QGIS for inspection and GDAL (`gdalwarp`, `gdal_translate`, `ogr2ogr`) in scripted, versioned Python pipelines. Record the source licence and provenance for every dataset (Gate 2 geometry rule).
- Vector UI and icons: Inkscape on the command line, exported at fixed DPI. Batch conversion: ImageMagick (`magick`).
- 3D: Blender headless (`blender -b -P script.py`). Blender MCP is optional and only for exploration; committed assets come from scripts.
- Painting: Krita or GIMP. Audio: Audacity with exported WAV or OGG and loudness noted.
- Generated assets are reproducible from scripts in `tools/assets/`. Never commit unlicensed or impersonating artwork.
