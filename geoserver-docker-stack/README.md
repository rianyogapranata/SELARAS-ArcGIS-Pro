# GeoServer Docker Stack

Containerized open-source geospatial server stack for publishing spatial data through GeoServer, storing layers in PostGIS, and managing services in a reproducible Docker environment.

## Portfolio Value

This project demonstrates geospatial infrastructure knowledge: Docker Compose, GeoServer administration, PostGIS storage, service publishing, environment configuration, and deployment documentation.

## Planned Services

- GeoServer for WMS, WFS, and tiled geospatial services.
- PostgreSQL/PostGIS for spatial database storage.
- pgAdmin for database administration.
- Persistent volumes for data, configuration, and database state.
- Environment-based configuration for local development and deployment.

## Suggested Repository Structure

```text
geoserver-docker-stack/
  docker-compose.yml  Service definitions
  config/             GeoServer and database configuration
  data/               Local seed data, excluded when private or large
  docs/               Deployment and publishing guides
  scripts/            Backup, restore, and initialization helpers
```

## Example Service URLs

```text
GeoServer: http://localhost:8080/geoserver
pgAdmin:   http://localhost:5050
PostGIS:   localhost:5432
```

## Publishing Workflow

1. Start the Docker Compose stack.
2. Load spatial data into PostGIS.
3. Create a GeoServer workspace and datastore.
4. Publish layers as WMS/WFS.
5. Connect a WebGIS frontend or desktop GIS client.

## Operational Considerations

- Use `.env` for credentials and ports.
- Keep private datasets out of Git.
- Back up PostGIS volumes before destructive updates.
- Document workspace, datastore, and layer naming conventions.
- Separate local development settings from production deployment settings.

## Resume Keywords

`GeoServer` `Docker` `Docker Compose` `PostGIS` `PostgreSQL` `WMS` `WFS` `Spatial Data Infrastructure` `Open Source GIS`

## License

MIT
