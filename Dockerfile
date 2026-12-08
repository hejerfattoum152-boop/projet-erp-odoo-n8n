# Dockerfile
# On part de l'image officielle Odoo 19
FROM odoo:19.0
# On passe en root pour installer les paquets
USER root
# On copie le fichier de dépendances dans l'image
COPY requirements.txt /tmp/requirements.txt
# On installe les dépendances Python
RUN pip3 install --no-cache-dir --break-system-packages -r /tmp/requirements.txt
# On revient à l'utilisateur odoo pour la sécurité
USER odoo