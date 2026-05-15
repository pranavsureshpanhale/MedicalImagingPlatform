# Contributing

## Development Flow

1. Create a feature branch from `main`.
2. Keep changes scoped to one service or one vertical slice.
3. Add or update tests for behavior changes.
4. Run local checks before opening a pull request.

```powershell
mvn -f backend/pom.xml test
cd frontend; npm run lint; npm test
cd ../ml-service; pytest
```

## Commit Style

Use concise, scoped messages:

- `feat(auth): add refresh token rotation`
- `fix(image): validate unsupported scan formats`
- `docs(k8s): document ingress setup`

## Pull Request Checklist

- Security-sensitive paths have validation and authorization checks.
- API changes are reflected in OpenAPI docs.
- User-facing frontend changes are responsive.
- New async behavior publishes or consumes documented Kafka events.
- Metrics and logs include correlation IDs where applicable.

