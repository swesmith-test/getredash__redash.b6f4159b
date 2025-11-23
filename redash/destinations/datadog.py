import logging
import os

import requests

from redash.destinations import BaseDestination, register
from redash.utils import json_dumps


class Datadog(BaseDestination):
    @classmethod
    def configuration_schema(cls):
        return {
            "type": "object",
            "properties": {
                "api_key": {"type": "string", "title": "API Key"},
                "tags": {"type": "string", "title": "Tags"},
                "priority": {"type": "string", "default": "normal", "title": "Priority"},
                # https://docs.datadoghq.com/integrations/faq/list-of-api-source-attribute-value/
                "source_type_name": {"type": "string", "default": "my_apps", "title": "Source Type Name"},
            },
            "secret": ["api_key"],
            "required": ["api_key"],
        }

    @classmethod
    def icon(cls):
        return "fa-datadog"


register(Datadog)
