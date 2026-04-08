import logging
from importlib.metadata import version
from typing import Final

APP_TITLE: Final = "Audio Spectrogram"
PACKAGE_NAME: Final = "audio-spectrogram"
LOGGER: Final = logging.getLogger(PACKAGE_NAME)

__version__ = version(PACKAGE_NAME)
