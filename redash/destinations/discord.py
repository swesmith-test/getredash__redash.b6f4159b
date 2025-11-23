import logging

import requests

from redash.destinations import BaseDestination, register
from redash.models import Alert
from redash.utils import json_dumps

colors = {
    # Colors are in a Decimal format as Discord requires them to be Decimals for embeds
    Alert.OK_STATE: "2600544",  # Green Decimal Code
    Alert.TRIGGERED_STATE: "12597547",  # Red Decimal Code
    Alert.UNKNOWN_STATE: "16776960",  # Yellow Decimal Code
}


class Discord(BaseDestination):

    @classmethod
    def icon(cls):
        return "fa-discord"


register(Discord)
