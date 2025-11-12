# Copyright 2024 Bytedance Ltd. and/or its affiliates
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
Utilities for tqdm progress bars
"""

import os
from ray.experimental.tqdm_ray import tqdm as ray_tqdm


def tqdm_wrapper(iterable=None, **kwargs):
    """
    Wrapper around ray.experimental.tqdm_ray.tqdm that respects TQDM_MININTERVAL environment variable.

    If TQDM_MININTERVAL is set, uses regular tqdm behavior with the specified mininterval.
    Otherwise, uses Ray's default tqdm behavior.

    Args:
        iterable: The iterable to wrap
        **kwargs: Additional keyword arguments to pass to tqdm

    Returns:
        tqdm progress bar instance
    """
    if "TQDM_MININTERVAL" in os.environ:
        mininterval = float(os.environ["TQDM_MININTERVAL"])
        kwargs["flush_interval_s"] = mininterval
    print(f"MY kwargs: {kwargs}")

    return ray_tqdm(iterable, **kwargs)
