"""
Authentication App

JWT-based authentication system with support for:
- Multi-platform authentication (web cookies + mobile tokens)
- Token refresh and revocation
- Session management
- Email verification
- Password reset
"""

default_app_config = 'apps.authentication.apps.AuthenticationConfig'
