import fcntl
import os
import sys
from enum import Enum

import videodev2


class Platform(Enum):
    VC4 = 0
    PISP = 1


_platform = Platform.VC4
try:
    for num in range(64):
        device = '/dev/video' + str(num)
        if os.path.exists(device):
            with open(device, 'rb+', buffering=0) as fd:
                caps = videodev2.v4l2_capability()
                fcntl.ioctl(fd, videodev2.VIDIOC_QUERYCAP, caps)
                decoded = videodev2.arr_to_str(caps.card)
                if decoded == "pispbe":
                    _platform = Platform.PISP
                    break
                elif decoded == "bcm2835-isp":
                    break
except Exception:
    pass


def get_platform():
    return _platform


def get_libcamera_data_dirs(component):
    """Return the directories to search for libcamera's data files, in priority order.

    :param component: Which data files to find, either "ipa" or "pipeline"
    :type component: str
    :return: List of directories, which may not all exist
    :rtype: list
    """
    platform_dir = "vc4" if get_platform() == Platform.VC4 else "pisp"
    source_dir = {"ipa": "src/ipa/rpi", "pipeline": "src/libcamera/pipeline/rpi"}[component]

    prefixes = ["/usr/local", "/usr"]
    # A libcamera installed alongside Python, for example in a conda environment, comes first.
    if sys.prefix not in prefixes:
        prefixes.insert(0, sys.prefix)

    return [os.path.join(os.path.expanduser("~/libcamera"), source_dir, platform_dir, "data")] + [
        os.path.join(prefix, "share/libcamera", component, "rpi", platform_dir) for prefix in prefixes
    ]
