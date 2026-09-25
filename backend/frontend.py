"""Serve the React entry point for known client routes on direct navigation."""

import os
import re

from starlette.exceptions import HTTPException
from starlette.staticfiles import StaticFiles

_CLIENT_ROUTE = re.compile(
    r"(?:login|register|usage|services|rag|admin|analytics|auth/oidc/callback|"
    r"project/[^/]+(?:/task/[^/]+)?)/?"
)


class FrontendFiles(StaticFiles):
    async def get_response(self, path, scope):
        try:
            return await super().get_response(path, scope)
        except HTTPException as exc:
            if exc.status_code != 404 or not _CLIENT_ROUTE.fullmatch(path.replace(os.sep, "/")):
                raise
            return await super().get_response("index.html", scope)
