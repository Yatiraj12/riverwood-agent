# app/utils/latency_tracker.py

import time


class LatencyTracker:

    def __init__(self):
        self.start_time = None

    def start(self):
        self.start_time = time.time()

    def stop(self):
        if self.start_time is None:
            return None

        latency = time.time() - self.start_time

        return round(latency, 3)