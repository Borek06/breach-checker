FROM node:24-alpine AS lint

RUN npm install -g htmlhint@1.9.2
WORKDIR /site
COPY index.html style.css script.js ./
RUN htmlhint index.html


FROM nginx:alpine

LABEL org.opencontainers.image.source="https://github.com/Borek06/breach-checker"
LABEL maintainer="Borys Rosada" autor="Borys Rosada" data="2026-11-05"

COPY --from=lint /site/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80