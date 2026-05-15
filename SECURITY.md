# Security

## Implemented Foundations

- BCrypt password hashing in the authentication service.
- JWT access tokens with role claims.
- Refresh token model with expiry and revocation fields.
- Spring Security authorization configuration.
- Validation annotations on API DTOs.
- CORS and secure header configuration.
- Environment-variable based secret configuration.

## Production Hardening Checklist

- Replace local JWT secret with a managed secret.
- Use HTTPS at the ingress/load balancer.
- Enable database TLS and least-privilege service accounts.
- Store object data in private S3/MinIO buckets with signed URL access.
- Add malware scanning for uploaded files.
- Enable dependency and container image scanning in CI.
- Configure retention policy for audit logs and medical reports.
- Review HIPAA, GDPR, and local regulatory requirements before real clinical use.

## Responsible Use

This platform is a portfolio and engineering reference project. It is not a medical device, must not be used for diagnosis, and requires clinical validation before any healthcare deployment.

