# -*- coding: utf-8 -*-

"""
Unitary tests for apifish.segmentation.postprocess module.
"""


import numpy as np
import pytest

from apifish.identification.mask_postprocess import clean_segmentation


# TODO add test for apifish.segmentation.label_instances
# TODO add test for apifish.segmentation.merge_labels
# TODO add test for apifish.segmentation.remove_disjoint
# TODO add test for apifish.segmentation.center_mask_coord
# TODO add test for apifish.segmentation.from_boundaries_to_surface
# TODO add test for apifish.segmentation.from_surface_to_boundaries
# TODO add test for apifish.segmentation.from_binary_to_coord
# TODO add test for apifish.segmentation.complete_coord_boundaries
# TODO add test for apifish.segmentation.from_coord_to_frame
# TODO add test for apifish.segmentation.from_coord_to_surface


@pytest.mark.parametrize("dtype", [bool, np.int64])
def test_clean_segmentation_keeps_objects_at_size_threshold(dtype):
    image = np.array([[1, 0, 2, 2, 0, 3, 3, 3]], dtype=dtype)
    expected = image.copy()
    expected[0, 0] = 0

    cleaned = clean_segmentation(image, small_object_size=2)

    np.testing.assert_array_equal(cleaned, expected)
    assert cleaned.dtype == image.dtype
