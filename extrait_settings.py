# --- Sécurité des cookies (étape 5) ---
SESSION_COOKIE_SECURE = True  # Cookies de session envoyés uniquement en HTTPS
CSRF_COOKIE_SECURE = True     # Cookies CSRF envoyés uniquement en HTTPS
SESSION_COOKIE_HTTPONLY = True  
CSRF_COOKIE_HTTPONLY = True     # JS ne peut pas lire le cookie CSRF
SESSION_COOKIE_SAMESITE = 'Lax'  # Protection contre CSRF (Lax = compromis sécurité/usage)
CSRF_COOKIE_SAMESITE = 'Lax'     # Protection contre CSRF (pareil)

# --- Redirection HTTPS et HSTS (étape 6)---
SECURE_SSL_REDIRECT = True  # Désactivé en local car ça fonctionnait pas sinon, True en prod
SECURE_HSTS_SECONDS = 3600     # Pareil, à activer en prod
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# --- Headers HTTP de sécurité (étape 7) -----
SECURE_CONTENT_TYPE_NOSNIFF = True  # Empêche le navigateur de "deviner" le type de contenu
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"  # Limite l’envoi du referer
X_FRAME_OPTIONS = "DENY"  # Interdit l’affichage du site dans une iframe (empêche le clickjacking)

# --- Content Security Policy (CSP) (étape 8) ---
INSTALLED_APPS = [
    'csp',
]
MIDDLEWARE = [
    'csp.middleware.CSPMiddleware',
]
CONTENT_SECURITY_POLICY = {
    'DIRECTIVES': {
        'default-src': ("'self'",),
        'script-src': ("'self'",),
        'style-src': ("'self'",),
    }
}
