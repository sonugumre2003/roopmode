import threading
import numpy
from PIL import Image
from keras import Model

from roop.typing import Frame

# NSFW filtering disabled
THREAD_LOCK = threading.Lock()
PREDICTOR = None
MAX_PROBABILITY = 1.0  # not used anymore


def get_predictor() -> Model:
    # No NSFW model is loaded
    global PREDICTOR
    with THREAD_LOCK:
        if PREDICTOR is None:
            PREDICTOR = None
    return PREDICTOR


def clear_predictor() -> None:
    global PREDICTOR
    PREDICTOR = None


def predict_frame(target_frame: Frame) -> bool:
    # Always return False (not NSFW)
    return False


def predict_image(target_path: str) -> bool:
    # Always return False (not NSFW)
    return False


def predict_video(target_path: str) -> bool:
    # Always return False (not NSFW)
    return False
