"""Scoped memory with a source and a time on every entry.

Scopes: `prospect:<id>` (what one person said or asked for), `work` (in-flight
commitments such as a promised follow-up), `business` (what the owner decided).
Writing a key again replaces the old entry (the old row keeps `replaced_by`).
Forgetting marks the entry forgotten with a reason; it is no longer recalled.
"""


class Memory:
    def __init__(self, store):
        self.s = store

    def remember(self, scope, key, value, source):
        now = self.s.now_ms()
        with self.s.tx():
            cur = self.s.one("SELECT id, value FROM memory WHERE scope=? AND key=? AND replaced_by IS NULL AND forgotten_ms IS NULL",
                             scope, key)
            if cur and cur["value"] == str(value):
                return cur["id"]
            cur_id = self.s.x("INSERT INTO memory(scope,key,value,source,at_ms) VALUES(?,?,?,?,?)",
                              scope, key, str(value), source, now).lastrowid
            if cur:
                self.s.x("UPDATE memory SET replaced_by=? WHERE id=?", cur_id, cur["id"])
        return cur_id

    def forget(self, scope, key=None, reason="asked"):
        now = self.s.now_ms()
        if key is None:
            self.s.x("UPDATE memory SET forgotten_ms=?, forget_reason=? WHERE scope=? AND forgotten_ms IS NULL", now, reason, scope)
        else:
            self.s.x("UPDATE memory SET forgotten_ms=?, forget_reason=? WHERE scope=? AND key=? AND forgotten_ms IS NULL",
                     now, reason, scope, key)

    def recall(self, scope):
        return self.s.q("SELECT key, value, source, at_ms FROM memory WHERE scope=? AND replaced_by IS NULL "
                        "AND forgotten_ms IS NULL ORDER BY at_ms", scope)

    def value(self, scope, key, default=None):
        r = self.s.one("SELECT value FROM memory WHERE scope=? AND key=? AND replaced_by IS NULL AND forgotten_ms IS NULL",
                       scope, key)
        return r["value"] if r else default

    def snapshot(self):
        """Every entry, current, replaced and forgotten, for memory/ files."""
        return self.s.q("SELECT * FROM memory ORDER BY id")
