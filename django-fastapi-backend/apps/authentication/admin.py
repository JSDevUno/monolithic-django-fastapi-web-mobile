"""Authentication admin."""
from django.contrib import admin
from apps.authentication.models import RefreshToken, UserSession, TokenBlacklist


@admin.register(RefreshToken)
class RefreshTokenAdmin(admin.ModelAdmin):
    """Admin for refresh tokens."""
    
    list_display = ['user', 'device_type', 'is_revoked', 'expires_at', 'created_at']
    list_filter = ['is_revoked', 'created_at']
    search_fields = ['user__email', 'token']
    readonly_fields = ['token', 'created_at', 'updated_at']
    
    def device_type(self, obj):
        return obj.device_info.get('device_type', 'unknown')
    
    actions = ['revoke_tokens']
    
    def revoke_tokens(self, request, queryset):
        updated = queryset.update(is_revoked=True)
        self.message_user(request, f'{updated} token(s) revoked.')
    revoke_tokens.short_description = 'Revoke selected tokens'


@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    """Admin for user sessions."""
    
    list_display = ['user', 'device_type', 'ip_address', 'is_active', 'last_activity']
    list_filter = ['is_active', 'device_type', 'created_at']
    search_fields = ['user__email', 'ip_address']
    readonly_fields = ['session_token', 'created_at', 'updated_at']
    
    actions = ['terminate_sessions']
    
    def terminate_sessions(self, request, queryset):
        count = 0
        for session in queryset:
            session.terminate()
            count += 1
        self.message_user(request, f'{count} session(s) terminated.')
    terminate_sessions.short_description = 'Terminate selected sessions'


@admin.register(TokenBlacklist)
class TokenBlacklistAdmin(admin.ModelAdmin):
    """Admin for blacklisted tokens."""
    
    list_display = ['user', 'token_type', 'reason', 'blacklisted_at', 'expires_at']
    list_filter = ['token_type', 'blacklisted_at']
    search_fields = ['user__email', 'token']
    readonly_fields = ['token', 'blacklisted_at']
