# WebGIS Template

Reusable WebGIS starter project for building interactive map applications with clean layer controls, popups, filters, basemaps, and deployment-ready frontend structure.

## Portfolio Value

This project highlights the ability to connect spatial services to usable web interfaces for public maps, internal dashboards, field support tools, and stakeholder review workflows.

## Planned Capabilities

- Interactive map with basemap switching.
- Layer groups for administrative boundaries, parcels, infrastructure, and analysis outputs.
- Popups with clean attribute formatting.
- Search and filter controls.
- GeoJSON and WMS/WFS layer support.
- Responsive layout for desktop and mobile users.
- Environment-based service URLs for local and production deployment.

## Suggested Repository Structure

```text
webgis-template/
  src/              Application source
  public/           Static assets
  docs/             Deployment and configuration notes
  examples/         Example layer configuration
```

## Technology Options

- Leaflet or OpenLayers
- Vite
- TypeScript or JavaScript
- GeoServer WMS/WFS
- GeoJSON
- Static hosting, Netlify, Vercel, or GitHub Pages

## Example Configuration

```json
{
  "layers": [
    {
      "id": "parcels",
      "title": "Parcels",
      "type": "wms",
      "url": "https://example.com/geoserver/wms",
      "layerName": "workspace:parcels"
    }
  ]
}
```

## User Experience Goals

- Fast layer toggling.
- Clear map controls.
- Readable popups.
- Minimal visual clutter.
- Mobile-friendly navigation.
- Easy configuration for new projects.

## Resume Keywords

`WebGIS` `Leaflet` `OpenLayers` `JavaScript` `GeoServer` `WMS` `WFS` `GeoJSON` `Interactive Mapping` `Frontend GIS`

## License

MIT
