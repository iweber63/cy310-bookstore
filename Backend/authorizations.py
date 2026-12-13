
# Application-level permissions based on your Profile table.

PERMISSIONS = {
    "ADMIN": {"VIEWTXN"},
    "MANAG": {"FULL", "VIEWTXN"},
    "USER": set()
}


def has_permission(profile, permission):
    """Check whether a profile has a specific permission."""
    if not profile:
        return False

    permissions = PERMISSIONS.get(profile.upper(), set())

    return "FULL" in permissions or permission in permissions


def is_admin(profile):
    return profile == "ADMIN"


def is_manager(profile):
    return profile == "MANAG"


def is_user(profile):
    return profile == "USER"
