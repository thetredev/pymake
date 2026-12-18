import subprocess
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from enum import Enum, IntEnum
from pathlib import Path

#from functools import wraps

type TargetCallable = Callable[..., TargetResult]


class Binary(Enum):
    EXECUTABLE = "executable"
    STATIC_LIBRARY = "static_library"
    SHARED_LIBRARY = "shared_library"


# TODO: make this better by adding more detailed result codes and handling
class TargetResult(IntEnum):
    OK      = 0
    ERROR   = 1


def discard_input_files(paths: list[Path], output_stamp: float) -> Iterator[Path]:
    for path in paths:
        if not path.exists():
            continue

        if not path.is_file():
            continue

        stamp = path.stat().st_mtime

        if stamp < output_stamp:
            yield path


def unglob_input_files(paths: list[Path]) -> Iterator[Path]:
    for path in paths:
        if '*' in path.as_posix():
            yield from unglob_input_files(list(Path(".").glob(path.as_posix())))
        else:
            yield path


@dataclass(frozen=False, eq=True)
class CC:
    executable: str
    target: Target | None = None

    def __call__(self, *args: str, **_) -> None:
        assert self.target is not None

        output_path = Path(self.target.output)
        output_stamp = output_path.stat().st_mtime if output_path.exists() else 0

        cmd = " ".join(args).split(" ")
        unglobbed = list(unglob_input_files([Path(arg) for arg in cmd]))

        discarded = list(discard_input_files(unglobbed, output_stamp))
        cmd = [path.as_posix() for path in unglobbed if path not in discarded]

        if any(Path(arg).exists() for arg in cmd):
            subprocess.run(
                args=[self.executable, *cmd, "-o", self.target.output],
                check=True
            )


# TODO: add support for linking stuff
@dataclass(frozen=False, eq=True)
class Target:
    name: str
    cc: CC
    output_path: str = "build"
    #binary: Binary
    #callback: TargetCallable | None = None

    def __post_init__(self) -> None:
        self.cc.target = self
        self.output = f"{self.output_path}/{self.name}"

    def configure(self, **kwargs) -> None:
        # TODO: sanitize sources, links, etc... (make sure files exist)
        # TODO: also make sure same files are skipped if -B is not passed (make vs make -B)
        print(f"Configuring {self.name} with options: {kwargs}")

    def build(self, **kwargs) -> None:
        print(f"Building {self.name} with options: {kwargs}")
        # TODO: actually invoke the build system (e.g., make, ninja) with the configured options
        #       or direct calls to gcc/g++/clang, etc.

    def __call__(self, *args) -> None:
        subprocess.run([self.output, *args], check=True)

    # TODO: maybe introduce generate() to generate make/ninja build files before building

    # @staticmethod
    # def create(
    #     name: str,
    #     cc: Compiler,
    #     binary: Binary,
    #     sources: list[str],
    # ) -> Callable[[TargetCallable], Callable[..., Any]]:
    #     def decorator(callback: TargetCallable) -> Callable[..., Any]:
    #         @wraps(callback)
    #         def wrapper(*args: Any, **kwargs: Any) -> Any:
    #             return callback(*args, **kwargs)

    #         targets.append(Target(name, cc, binary, sources, callback=wrapper))
    #         return wrapper

    #     return decorator


targets: list[Target] = []


# def call_targets() -> None:
#     """Call all `Target` instance callbacks."""
#     for target in targets: # TODO: group targets for parallel execution and/or dependency resolution
#         assert target.callback is not None

#         print(f"Before target callback ({target.name})")
#         result = target.callback(target)

#         if result == TargetResult.OK:
#             print(f"After target callback (target={target.name})")
#         else:
#             print(f"Error occurred during target callback (target={target.name})")
