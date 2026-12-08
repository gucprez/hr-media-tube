"""Punto de entrada para cPanel «Setup Python App» (Passenger, WSGI).

La app es FastAPI (ASGI); a2wsgi la adapta. En cPanel:
  Application startup file = passenger_wsgi.py · Application Entry point = application
"""
from a2wsgi import ASGIMiddleware

from faro.app import app

application = ASGIMiddleware(app)
