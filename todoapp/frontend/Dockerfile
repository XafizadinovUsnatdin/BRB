# Frontend statik fayllarini (index.html, app.js, styles.css) nginx orqali serve qilish.
FROM nginx:alpine

# Custom nginx config: `/api/*` ni backend'ga proxy qiladi
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Frontend papkasini nginx default web root'ga copy qilamiz
COPY . /usr/share/nginx/html
