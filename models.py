class Spaceship:
    VALID_TYPES = ["исследовательский", "боевой"]
    VALID_STATUSES = ["доступен", "в миссии", "на ремонте"]

    def __init__(self, spaceship_id, name, type_, status="доступен"):
        if type_ not in self.VALID_TYPES:
            raise ValueError(f"Тип корабля должен быть одним из: {self.VALID_TYPES}")
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Статус корабля должен быть одним из: {self.VALID_STATUSES}")

        self.spaceship_id = spaceship_id
        self.name = name
        self.type_ = type_
        self.status = status

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError(f"Статус должен быть одним из: {self.VALID_STATUSES}")
        self.status = new_status

    def to_dict(self):
        return {
            "spaceship_id": self.spaceship_id,
            "name": self.name,
            "type_": self.type_,
            "status": self.status
        }



class Mission:
    VALID_GOALS = ["исследование", "защита"]
    VALID_STATUSES = ["запланирована", "в процессе", "завершена"]

    def __init__(self, mission_id, name, goal, status="запланирована"):
        if goal not in self.VALID_GOALS:
            raise ValueError(f"Цель миссии должна быть одной из: {self.VALID_GOALS}")
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Статус миссии должен быть одним из: {self.VALID_STATUSES}")

        self.mission_id = mission_id
        self.name = name
        self.goal = goal
        self.status = status
        self.spaceships = []

    def add_spaceship(self, spaceship):
        if spaceship not in self.spaceships:
            self.spaceships.append(spaceship)

    def to_dict(self):
        return {
            "mission_id": self.mission_id,
            "name": self.name,
            "goal": self.goal,
            "status": self.status,
            "spaceships": [ship.to_dict() for ship in self.spaceships]
        }



class CrewMember:
    VALID_ROLES = ["капитан", "инженер", "пилот"]

    def __init__(self, member_id, name, role):
        if role not in self.VALID_ROLES:
            raise ValueError(f"Роль должна быть одной из: {self.VALID_ROLES}")

        self.member_id = member_id
        self.name = name
        self.role = role

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "role": self.role
        }