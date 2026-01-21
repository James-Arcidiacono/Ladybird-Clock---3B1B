#!C:\Users\s61826ja\AppData\Local\anaconda3\envs\ladybird_env\python.exe
# -*- coding: utf-8 -*-
"""
Input validation

@author: James Arcidiacono
"""
import numpy as np

from typing import (
    List,
    Union,
    Tuple,
)


class InputValidation:
    """
    Static validation and normalisation utilities for data products.

    This class must never be instantiated.
    """

    # -------------------- Normalisation helpers --------------------

    @staticmethod
    def _ensure_list(
            x: Union[str, List[str], Tuple]
        ) -> List:
        """
        Normalise inputs for galfind.
        """

        # -------------------- Strings --------------------

        if isinstance(x, str):
            return [x]
        
        # -------------------- NumPy arrays --------------------

        if isinstance(x, np.ndarray):
            # Convert numpy arrays to a flat Python list
            return x.tolist()


        # -------------------- Fallback --------------------

        return [x]