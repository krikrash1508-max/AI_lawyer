"""Daily limit of Claude reviews per visitor for the public demo (ADR-0010).

A soft limit: the visitor is identified by IP, which can change. The hard limit is the
spend limit of the API key's workspace in the Anthropic Console.
"""
import datetime
import threading


class DailyLimit:
    def __init__(self, per_day):
        self.per_day = per_day
        self._day = None
        self._counts = {}
        self._lock = threading.Lock()

    def _today(self):
        return datetime.datetime.now(datetime.timezone.utc).date()

    def allow(self, visitor):
        """Count one review for `visitor`; False if today's limit is already used up."""
        with self._lock:
            today = self._today()
            if today != self._day:  # new day (UTC): start counting again
                self._day, self._counts = today, {}
            used = self._counts.get(visitor, 0)
            if used >= self.per_day:
                return False
            self._counts[visitor] = used + 1
            return True
