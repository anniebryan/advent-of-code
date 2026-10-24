from abc import ABC, abstractmethod


def _is_num(s: str) -> bool:
    try:
        int(s)
        return True
    except ValueError:
        return False


class Instruction(ABC):

    @abstractmethod
    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        pass


class SndInstruction(Instruction):
    def __init__(self, x: str | int):
        self.x = x

    @classmethod
    def from_line(cls, line: str) -> "SndInstruction":
        parts = line.split()
        assert parts[0] == "snd"
        assert len(parts) == 2
        x = parts[1]
        x = int(x) if _is_num(x) else str(x)
        return SndInstruction(x)

    def __repr__(self) -> str:
        # return f"Sound instruction with x={self.x}"
        return f"snd {self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        value = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        return registers, value, i + 1, False


class SetInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "SetInstruction":
        parts = line.split()
        assert parts[0] == "set"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        assert not _is_num(x)
        y = int(y) if _is_num(y) else str(y)
        return SetInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Set instruction with x={self.x}, y={self.y}"
        return f"set {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class AddInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "AddInstruction":
        parts = line.split()
        assert parts[0] == "add"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        assert not _is_num(x)
        y = int(y) if _is_num(y) else str(y)
        return AddInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Add instruction with x={self.x}, y={self.y}"
        return f"add {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] += registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class SubInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "SubInstruction":
        parts = line.split()
        assert parts[0] == "sub"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        assert not _is_num(x)
        y = int(y) if _is_num(y) else str(y)
        return SubInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Sub instruction with x={self.x}, y={self.y}"
        return f"sub {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] -= registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class MulInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "MulInstruction":
        parts = line.split()
        assert parts[0] == "mul"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        assert not _is_num(x)
        y = int(y) if _is_num(y) else str(y)
        return MulInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Multiply instruction with x={self.x}, y={self.y}"
        return f"mul {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] *= registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class ModInstruction(Instruction):
    def __init__(self, x: str, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "ModInstruction":
        parts = line.split()
        assert parts[0] == "mod"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        assert not _is_num(x)
        y = int(y) if _is_num(y) else str(y)
        return ModInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Modulo instruction with x={self.x}, y={self.y}"
        return f"mod {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        registers[self.x] = registers.get(self.x, 0)
        registers[self.x] %= registers.get(self.y, 0) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + 1, False


class RcvInstruction(Instruction):
    def __init__(self, x: str | int):
        self.x = x

    @classmethod
    def from_line(cls, line: str) -> "RcvInstruction":
        parts = line.split()
        assert parts[0] == "rcv"
        assert len(parts) == 2
        x = parts[1]
        x = int(x) if _is_num(x) else str(x)
        return RcvInstruction(x)


    def __repr__(self) -> str:
        # return f"Recover instruction with x={self.x}"
        return f"rcv {self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        val = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        if val == 0:
            return registers, None, i + 1, False
        return registers, None, i, True


class RcvPart2Instruction(Instruction):
    def __init__(self, x: str):
        self.x = x

    @classmethod
    def from_line(cls, line: str) -> "RcvPart2Instruction":
        parts = line.split()
        assert parts[0] == "rcv"
        parts = line.split()
        assert parts[0] == "rcv"
        assert len(parts) == 2
        x = parts[1]
        assert not _is_num(x)
        return RcvPart2Instruction(x)

    def __repr__(self) -> str:
        # return f"Receive instruction with x={self.x}"
        return f"rcv {self.x}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        return registers, None, i, True


class JgzInstruction(Instruction):
    def __init__(self, x: str | int, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "JgzInstruction":
        parts = line.split()
        assert parts[0] == "jgz"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        x = int(x) if _is_num(x) else str(x)
        y = int(y) if _is_num(y) else str(y)
        return JgzInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Jump instruction with x={self.x}, y={self.y}"
        return f"jgz {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        val = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        if val <= 0:
            return registers, None, i + 1, False
        offset = int(registers.get(self.y, 0)) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + offset, False


class JnzInstruction(Instruction):
    def __init__(self, x: str | int, y: str | int):
        self.x = x
        self.y = y

    @classmethod
    def from_line(cls, line: str) -> "JnzInstruction":
        parts = line.split()
        assert parts[0] == "jnz"
        assert len(parts) == 3
        x = parts[1]
        y = parts[2]
        x = int(x) if _is_num(x) else str(x)
        y = int(y) if _is_num(y) else str(y)
        return JnzInstruction(x, y)

    def __repr__(self) -> str:
        # return f"Jump instruction with x={self.x}, y={self.y}"
        return f"jnz {self.x} {self.y}"

    def execute(
        self,
        registers: dict[str, int],
        i: int,
    ) -> tuple[dict[str, int], int | None, int, bool]:
        val = int(registers.get(self.x, 0)) if isinstance(self.x, str) else int(self.x)
        if val == 0:
            return registers, None, i + 1, False
        offset = int(registers.get(self.y, 0)) if isinstance(self.y, str) else int(self.y)
        return registers, None, i + offset, False

