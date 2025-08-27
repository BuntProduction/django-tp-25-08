# Etape 3:

Je vois 7 warnings.
3 warnings que je comprends :
?: (security.W008) Your SECURE_SSL_REDIRECT setting is not set to True.
--> ça veut dire que l'on peut consulter le site enhttp car il n'y a pas de redirection automatique
?: (security.W018) You should not have DEBUG set to True in deployment.
--> le mode débug est activé ce qui est une vraie faille
?: (security.W012) SESSION_COOKIE_SECURE is not set to True.
--> les cookies ne sont pas sécurisés

# Etape 4:

Debug doit être False en production car il ne pourrait envoyer des états de variable etc... donc il ne faut pas exposer ça en prod

# Etape 5 : Sécurisation des cookies

Voici les paramètres à ajouter dans settings.py pour renforcer la sécurité :

- SESSION_COOKIE_SECURE = True
- CSRF_COOKIE_SECURE = True
- SESSION_COOKIE_HTTPONLY = True
- CSRF_COOKIE_HTTPONLY = True
- SESSION_COOKIE_SAMESITE = 'Lax' --> https://docs.djangoproject.com/en/5.2/ref/settings/#std-setting-SESSION_COOKIE_SAMESITE
- CSRF_COOKIE_SAMESITE = 'Lax'
  Cela force les cookies à être envoyés uniquement en HTTPS, empêche JS de les lire, et protège contre les attaques CSRF.

# Etape 6 HTTPS et HSTS

SECURE_SSL_REDIRECT force la redirection de tout le trafic HTTP vers HTTPS
HSTS (HTTP Strict Transport Security) indique au navigateur de toujours utiliser HTTPS pour le domaine (et sous-domaines si activé).
Paramètres utilisés :

- SECURE_SSL_REDIRECT = True
- SECURE_HSTS_SECONDS = 3600 (1h)
- SECURE_HSTS_INCLUDE_SUBDOMAINS = True
- SECURE_HSTS_PRELOAD = True

# Etape 7 : Headers HTTP

- SECURE_CONTENT_TYPE_NOSNIFF = True : empêche le navigateur de deviner le type de contenu (protège contre XSS).
- SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin" : limite l’envoi du referer pour éviter les fuites d’URL
- X_FRAME_OPTIONS = "DENY" : interdit l’affichage du site dans une iframe (protège contre le clickjacking..) --> Le clickjacking c'est une attaque où un site malveillant affiche le site dans une iframe invisible pour piéger l’utilisateur et lui faire cliquer sur des boutons sans qu'il le veuille

# Etape 8 : Content Security Policy (CSP)

Ajout d’un middleware CSP pour bloque les failles XSS.
Politique stricte : seuls les scripts et styles venant du site lui-même sont autorisés

- CSP_DEFAULT_SRC = ("'self'",)
- CSP_SCRIPT_SRC = ("'self'",)
- CSP_STYLE_SRC = ("'self'",)

et voici en console: Refused to execute inline script because it violates the following Content Security Policy directive: "script-src 'self'". Either the 'unsafe-inline' keyword, a hash ('sha256-dwsg4N8GdnLAMKhWGpi6i3qpO0g5qty+uTAhF99ovcE='), or a nonce ('nonce-...') is required to enable inline execution.

# Etape 9

Je n'arrive pas à faire fonctionner cette étape avec DJANGO_SECURE
