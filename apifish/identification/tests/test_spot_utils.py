# -*- coding: utf-8 -*-

"""
Unitary tests for apifish.detection.utils module.
"""

import numpy as np

from apifish.identification.spot_utils import compute_snr_spots


# TODO test apifish.detection.convert_spot_coordinates
# TODO add test for apifish.detection.get_object_radius_pixel
# TODO add test for apifish.detection.get_object_radius_nm
# TODO add test for apifish.detection.build_reference_spot
# TODO add test for apifish.detection.get_breaking_point


def test_compute_snr_spots():
    image = np.arange(49, dtype=np.uint16).reshape(7, 7)
    image[3, 3] = 100
    spots = np.array([[3, 3]], dtype=np.int64)
    background = np.ones_like(image, dtype=bool)
    background[1:6, 1:6] = False

    snr = compute_snr_spots(image, spots, voxel_size=1, spot_radius=1)

    pixels = image[background]
    np.testing.assert_allclose(snr, (100 - pixels.mean()) / pixels.std())
