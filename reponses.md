# reponses.md

## Etape 3 : Diagnostic sécurité

- Plusieurs warnings détectés (Pas de redirection HTTPS, cookies non sécurisés, DEBUG activé...)

## Etape 4 : DEBUG

- DEBUG doit être False en production pour ne pas exposer d’informations sensibles.

## Etape 5 : Sécurisation des cookies

- Les cookies sont sécurisés pour limiter les risques de vol ou d’attaque CSRF.

## Etape 6 : HTTPS et HSTS

- SECURE_SSL_REDIRECT force la redirection HTTP vers HTTPS
- HSTS force le navigateur à utiliser HTTPS pour l'url

## Etape 7 : Headers HTTP

- SECURE_CONTENT_TYPE_NOSNIFF : bloque certains XSS
- SECURE_REFERRER_POLICY : limite l’envoi du referer
- X_FRAME_OPTIONS : protège contre le clickjacking

## Etape 8 : Content Security Policy (CSP)

- Middleware CSP ajouté pour bloquer l’exécution de scripts non autorisés (pour le XSS).
- Politique stricte : seuls les scripts/styles du site sont autorisés.

## Etape 9 :

- Problème technique avec HTTPS local sous Python 3.12, le package django-sslserver ne marchait pas j'ai donc dû désactivé le SSL

## Etape 10 :

- extrait_settings.py
