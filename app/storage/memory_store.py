from dataclasses import dataclass, field

@dataclass
class UserGate:
    reached_filter: bool = False
    attempted_test: bool = False
    passed: bool = False
    last_submission_text: str = ""

@dataclass
class MemoryStore:
    users: dict[int, UserGate] = field(default_factory=dict)

    def get(self, user_id: int) -> UserGate:
        if user_id not in self.users:
            self.users[user_id] = UserGate()
        return self.users[user_id]