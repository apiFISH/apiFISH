# -*- coding: utf-8 -*-
"""
Unitary tests for apifish.segmentation.nuc_segmentation module.
"""


import numpy as np

from apifish.identification.nuc_segmentation import remove_segmented_nuc


# TODO add test for apifish.segmentation.unet_3_classes_nuc
# TODO add test for apifish.segmentation.apply_unet_3_classes
# TODO add test for apifish.segmentation.from_3_classes_to_instances


def test_remove_segmented_nuc_empty_image():
    image = np.zeros((32, 32), dtype=np.uint16)
    mask = np.zeros_like(image, dtype=bool)

    result = remove_segmented_nuc(image, mask)

    np.testing.assert_array_equal(result, image)
    assert result.dtype == image.dtype
