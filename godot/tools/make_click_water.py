"""Rebuild only sfx/click_water.wav (the recorder click, then water at the dock) with the recorded-water water()."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from make_audio import click, water, norm, save, SR, OUT
x = np.concatenate([click(.04, 2800, 1, 105), np.zeros(int(.25 * SR)), water(1.4)])
save(os.path.join(OUT, "sfx", "click_water.wav"), norm(x, 0.8))
print("click_water.wav")
