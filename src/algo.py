#!C:\Users\s61826ja\AppData\Local\anaconda3\envs\ladybird_env\python.exe
# -*- coding: utf-8 -*-
"""
@author: James Arcidiacono
"""

import numpy as np
import time

from typing import (
    Union
)

from src.validation import InputValidation

class Algo:
    def __init__(
            self
        ):
        
        self.prob_generator = np.random.default_rng()


    def left_or_right(
            self,
            N: int
        ):
        """
        Determine whether ladybird jumps right or left
        """
        return self.prob_generator.random(N) < 0.5 

    def determine_positon(
            self,
            current_positions: Union[int, np.ndarray]
        ) -> int:

        current_positions = np.array(InputValidation._ensure_list(current_positions), dtype=int)
        
        next_postion = np.zeros(len(current_positions))
        right_steps = self.left_or_right(len(current_positions))
        
        walks = np.ones(len(right_steps))
        walks[~right_steps] *= -1

        next_postion = current_positions + walks

        quotient = next_postion % 12
        quotient[quotient == 0] = 12
        return quotient


    def run_simulation(
            self, 
            n_ladybirds: int
        ) -> np.ndarray:

        time_start = time.time()

        arr = np.full(n_ladybirds, 12)
        step = self.determine_positon(np.full(n_ladybirds, 12))
        arr = np.vstack((arr, step))

        completed_runs = np.zeros(n_ladybirds, dtype=bool)
        step_counter = 1

        unique_timeline = np.vstack((
            np.full(n_ladybirds, 1), 
            np.full(n_ladybirds, 2)
        ))

        while not np.all(completed_runs):
            step = self.determine_positon(step)
            arr = np.vstack((arr, step))
            step_counter += 1

            unique_list = []
            for i in range(n_ladybirds):
                if completed_runs[i]:
                    unique_list.append(12)

                else:
                    unique = np.unique(arr[:, i]).size
                    unique_list.append(unique)
                    if unique == 12:
                        completed_runs[i] = True

            unique_timeline = np.vstack((
                unique_timeline,
                np.array(unique_list)
            ))

            if step_counter % 10 == 0:
                time_step = time.time()
                print(f"{step_counter} steps took {(time_step - time_start):.1f}s")

        return arr, unique_timeline
