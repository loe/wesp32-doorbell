# boot.py - runs on boot before main.py
# This file is for low-level setup

import gc

# Run garbage collection to free memory
gc.collect()
